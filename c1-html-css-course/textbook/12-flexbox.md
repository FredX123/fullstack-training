# 12 — Flexbox sizing and alignment

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Understand direct children, available width and basic CSS alignment.

**Prepare** Open Flexbox inspection for the toolbar. Set the window wide enough to see the 600px maximum and then resize narrower.

**Predict** When the toolbar narrows, which of its three items absorbs the lost width? Does changing `align-items` distribute them across the row?

## Topics and examples

- [Find the main axis](#find-the-main-axis)
- [Basis, growth and shrinkage](#basis-growth-and-shrinkage)
- [A flexible station toolbar](#a-flexible-station-toolbar)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[03:43:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=13438s)–[04:15:21](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=15321s) · Source lesson 12.

</details>

<!-- /course:video -->

## Find the main axis

Flexbox distributes boxes along one main axis at a time. The default flex direction is row, with the main axis running across a left-to-right English page. The cross axis runs vertically. In a column, the main axis is vertical and cross axis horizontal. `justify-content` distributes leftover space along the main axis; `align-items` sets how items line up on the cross axis. If a growing item consumes all main-axis free space, there may be nothing left for justify-content to distribute. `gap` reserves explicit spacing between flex items.

Flex layout applies to direct children. It does not change the inside of those children unless they themselves establish a layout. The default no-wrap rule keeps items on one line. Add `flex-wrap: wrap` when items may move to another line and the interface should avoid crowding. Each flex line makes its own sizing decisions.

## Basis, growth and shrinkage

An item starts from its flex basis, then the layout algorithm distributes free space or negotiates a shortage. Growth factors divide positive free space. Shrink factors together with the items' base sizes determine how they share negative space. A grow factor of zero prevents absorbing extra main-axis space. `flex: 0 0 96px` gives a 96px flex basis with no growth or shrink. `flex: 1` allows the item to take leftover room. When a flex child refuses to shrink past its contents, inspect its minimum size. `min-width: 0` can permit a row item to shrink; decide separately how content should wrap.

A row of flexible controls and a grid of equal column tracks solve different problems. Flex sizes are negotiated within a line, so a wrapped line can distribute space differently from its neighbor. Choose grid when independent rows need common column boundaries. Choose flex when content and remaining room should govern a horizontal or vertical sequence.

### Keep a flexible center readable

A header's middle section may grow yet stop at a maximum width. Once it reaches that maximum, the parent's justification can distribute any remaining room between groups. A minimum width has the opposite role. It protects contents from getting narrower, so check that the protected width will still fit on mobile. As a site grows, separate header-specific styles into a second stylesheet after shared styles. Later matching rules still participate in source order when precedence and specificity tie.

## A flexible station toolbar

**Run** Open `index.html`, then resize from wide to narrow while watching the input.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/12-flexbox/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A flexible station toolbar</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <h1>Station toolbar</h1>
    <div class="toolbar">
      <span class="identity">Field notes</span>
      <label class="search">Find a note <input type="search" placeholder="Trail or date"></label>
      <button class="action" type="button">Export</button>
    </div>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/12-flexbox/styles.css)

```css
body { margin: 1rem; font-family: system-ui, sans-serif; }
.toolbar {
  display: flex;
  align-items: center;
  gap: 12px;
  max-width: 600px;
  padding: 12px;
  background: #edf5ef;
}
.identity { flex: 0 0 96px; font-weight: 700; }
.search { flex: 1; min-width: 0; }
.search input {
  box-sizing: border-box;
  width: 100%;
  padding: 6px;
  font: inherit;
}
.action { flex: none; padding: 8px; font: inherit; }
```

<!-- /course:listings -->

The identity holds a fixed basis and the action retains its own content size. The label, a flex item, gives its child input the full local width. The outer alignment is vertical.

**Expected** The input changes width as space changes. Identity and button retain their widths while there is enough room. The shorter boxes are centered vertically.

**Demonstrate** Switch `align-items` to `start`, then remove `min-width: 0` and inspect the change in the search label at a narrow width.

**Inspect** Use the Flexbox overlay to trace the three direct items. Compare the width of the input to the width of its label.

**Try it independently** Replace the fixed identity basis with a larger one and observe the effect on available search width.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/12-flexbox-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Flexbox negotiates item sizes along one axis. Read direction before choosing an alignment property and check minimum sizes when items refuse to shrink.

**Readiness check** Explain why the input gets narrower without the Export button getting narrower.

1. What changes when flex-direction switches from row to column?
2. How do basis, grow and shrink work together?
3. Can justify-content distribute space after a growing item consumes it?
