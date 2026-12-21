# 15 — Absolute positioning and containing blocks

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Understand insets, normal flow, fixed positioning and stacking order.

**Prepare** Open the demo and find `.cover` and both badges. Have an unmodified copy available after toggling positioning.

**Predict** If the cover wrapper loses its relative position, where will the time badge go?

## Topics and examples

- [Choose which box owns the coordinates](#choose-which-box-owns-the-coordinates)
- [Keep overlays legible](#keep-overlays-legible)
- [Badges anchored to a cover](#badges-anchored-to-a-cover)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[05:07:14](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=18434s)–[05:33:49](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=20029s) · Source lesson 15.

</details>

<!-- /course:video -->

## Choose which box owns the coordinates

An absolutely positioned element leaves normal flow. Its inset offsets resolve against a containing block. A common way to establish one is to set `position: relative` on the intended ancestor. Without an offset, that relative position leaves the ancestor where normal layout placed it. The child's absolute position can then be placed at a corner of that ancestor using top or bottom and left or right. Other features can establish containing blocks too, such as transforms. For this lesson, the deliberate position declaration keeps ownership visible in the code.

If you remove the positioned ancestor, the absolute child looks up the ancestor chain for another applicable containing block. It may end up in a distant corner. The right and bottom offsets here are measured inward from the containing block boundaries. Browser overlays show the resulting badges and their wrapper. Compare with a fixed badge, which commonly stays in a viewport corner during scroll.

## Keep overlays legible

An absolute badge paints on top of a picture without contributing to its height. Use two independent corners for short labels. On a tiny card, two lengthy badges can collide because layout is not allocating width for them. Limit badge text, increase clearance or put important information back in normal flow. Decoration can overlay the art, but a label with essential meaning needs readable color contrast. Use ordinary text for such labels so a screen reader can reach it in document order.

Overlaps can happen because of paint order, stacking contexts and deliberate z-index values. In this demo the cover and its badges are modest enough to use natural paint order. If you later place a tooltip over a card with `overflow: hidden`, remember that a large z-index cannot escape the clipping ancestor.

### Position a count on a header action

An already fixed header can also act as a containing block for absolute children. For a small notification count, anchor to the particular control inside the header instead. Give that control or its wrapper relative position, then place the small count near its top corner. Negative top or right offsets let the count overlap the edge. Preserve room for two or more digits and convey the count in the control's accessible text or description. An ancestor that clips overflow can cut off the overlapping part.

## Badges anchored to a cover

**Run** Open `index.html`, then narrow the browser while watching each badge.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/15-absolute-position/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Badges anchored to a cover</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <article class="card">
      <div class="cover">
        <img src="../assets/river-bend.png" width="320" height="180" alt="Pines on the bank of a winding river">
        <span class="tag new">New</span>
        <span class="tag length">6 min read</span>
      </div>
      <h1>Riverside measurements</h1>
      <p>Use three markers to compare water depth.</p>
    </article>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/15-absolute-position/styles.css)

```css
body { margin: 1rem; font-family: system-ui, sans-serif; }
.card { max-width: 320px; }
.cover { position: relative; }
.cover img { display: block; width: 100%; height: auto; border-radius: 8px; }
.tag {
  position: absolute;
  padding: 4px 7px;
  border-radius: 4px;
  background: #203930;
  color: white;
  font-size: .85rem;
}
.new { top: 8px; left: 8px; }
.length { bottom: 8px; right: 8px; }
h1 { font-size: 1.2rem; }
```

<!-- /course:listings -->

The cover's image sets the cover height through normal flow. Both badges leave that flow. Their offsets reference the cover wrapper.

**Expected** New sits at the top left and reading time at the bottom right. The title remains below the picture.

**Demonstrate** Disable `position: relative` while watching the badge corner. Restore it, then add a second card to confirm each badge can have a separate reference box.

**Inspect** Select `.length` and compare its right edge with the cover edge, then examine its closest positioned ancestor.

**Try it independently** Move the reading-time badge to top right. Reduce the viewport and check how much room is left for both labels.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/15-absolute-position-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Use a positioned ancestor as the coordinate system for absolute children. Keep enough flow content to size the wrapper and check overlays at narrow widths.

**Readiness check** Show and explain the difference between a viewport-pinned control and a card-corner badge.

1. Why is relative positioning useful with no relative offsets?
2. Which content sizes a wrapper if its overlays are absolute?
3. Why can a tooltip be cut off even at a high z-index?
