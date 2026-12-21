# 14 — Fixed positioning and stacking

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Know normal flow, padding, flexbox and basic browser scrolling.

**Prepare** Open a viewport under 760px high so the article visibly scrolls. Find the bar and the top offset on main.

**Predict** What will cover the title when the main content’s top padding is removed? What happens to the bar after scrolling?

## Topics and examples

- [Fix a box to the viewport](#fix-a-box-to-the-viewport)
- [Control overlap and anchor navigation](#control-overlap-and-anchor-navigation)
- [A pinned field notebook header](#a-pinned-field-notebook-header)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[04:44:36](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=17076s)–[05:07:14](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=18434s) · Source lesson 14.

</details>

<!-- /course:video -->

## Fix a box to the viewport

A normal element occupies a place in flow. A fixed box is removed from normal flow and commonly positioned relative to the viewport. In `position: fixed; top: 0; left: 0; right: 0;`, the side insets can stretch an auto-width box across the viewport. New content in flow can start beneath it because layout did not reserve its height. Put padding or an equivalent reserved area on the content container when you need its first heading visible.

Fixed positioning suits small persistent UI, such as a header or a narrow navigation region. A fixed left rail can use top, bottom and left insets and a known width. Content needs an equivalent left offset. On a small display that eats into reading space. Before fixing a sidebar, decide how it should collapse or reflow. Sticky positioning is a separate supplement. A sticky element keeps a flow slot and sticks within its scrolling context after it reaches an inset.

## Control overlap and anchor navigation

Two boxes can paint over the same position. Use `z-index` within a stacking context to set their relative paint order. A larger integer can bring a box forward in the same context. A child may remain behind an outside sibling when its parent forms a lower stacking context. Avoid trying to solve every overlap by increasing the number. Inspect which ancestors create contexts and whether content is placed where it belongs.

A fixed header can hide the target reached by an in-page link. As a useful supplement, set scroll margin on anchor targets so the browser aims a bit above them. Check the page by scrolling and by following links with both pointer and keyboard. Increase zoom, because a fixed bar sized for a short label can obscure content when the label wraps.

## A pinned field notebook header

**Run** Open `index.html`. Scroll until the middle section reaches the bar, then reload and choose its Jump link.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/14-fixed-position/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A pinned field notebook header</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="bar">
    <strong>Field notebook</strong>
    <a href="#reading">Jump to reading</a>
  </header>
  <main>
    <h1>Morning check</h1>
    <section><h2>Before the reading</h2><p>Prepare the depth marker and notebook.</p></section>
    <section id="reading"><h2>River reading</h2><p>Depth is 18 centimetres at the dock.</p></section>
    <section><h2>After the reading</h2><p>Return the marker to the station.</p></section>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/14-fixed-position/styles.css)

```css
body { margin: 0; font-family: system-ui, sans-serif; }
.bar {
  position: fixed;
  inset: 0 0 auto;
  z-index: 2;
  box-sizing: border-box;
  min-height: 54px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 8px 16px;
  color: white;
  background: #214c40;
}
.bar a { color: inherit; }
main { padding: 70px 16px 16px; }
section {
  box-sizing: border-box;
  min-height: 54vh;
  padding: 12px;
  margin-bottom: 15px;
  border: 1px solid #91a99e;
  scroll-margin-top: 68px;
}
```

<!-- /course:listings -->

`inset: 0 0 auto` means top 0, both sides 0, bottom auto. Main's top padding reserves room separately. Section scroll margin leaves the anchor heading below the pinned bar.

**Expected** The bar stays at the viewport top. The heading starts below it both on load and after the anchor jump.

**Demonstrate** Disable main's top padding on a fresh load and compare with disabling the section's scroll margin after navigating to the target.

**Inspect** Check the bar's position in the box overlay before and after scrolling. Compare its high stacking order to normal content.

**Try it independently** Add a longer label, zoom to 200%, and check whether the header still leaves enough reserved space.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/14-fixed-position-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Fixed elements leave normal flow. Reserve content clearance, use insets deliberately and check overlays and anchor targets.

**Readiness check** Explain why a fixed bar overlaps on scroll but still needs independent initial spacing.

1. Why can a fixed header cover a heading?
2. Where do z-index values compete?
3. How does fixed differ from sticky?
