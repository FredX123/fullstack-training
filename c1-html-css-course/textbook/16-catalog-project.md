# 16 — Finish a resource catalog

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Use grid for a gallery, flexbox for controls, and positioned wrappers for overlays.

**Prepare** Open the catalog with the shared local art and make the page wide enough for three cards, then enable a narrow responsive view. Locate the search label, jump links and tooltip before teaching.

**Predict** When the sidebar moves above the grid at a narrow width, which selectors keep the card time badges in the same local corners?

## Topics and examples

- [Integrate from the outside inward](#integrate-from-the-outside-inward)
- [Make a preview component](#make-a-preview-component)
- [Make the tooltip available on focus](#make-the-tooltip-available-on-focus)
- [Field Notes catalog](#field-notes-catalog)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[05:33:49](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=20029s)–[06:07:46](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=22066s) · Source lesson 16.

</details>

<!-- /course:video -->

## Integrate from the outside inward

Start with landmarks and readable source order. The header introduces the catalog and offers search-field access. The category navigation reaches sections by local links. Main contains a gallery of resource articles. Read the document before adding styles. Decide which groups require a flex row and which need a grid. A navigation region can use text labels with simple supporting icons. Decorative icon content should avoid duplicating those labels in the accessibility tree.

Build the shell before styling the cards. At wide widths the outer grid establishes a column for navigation and another for content. The inner grid aligns cards in independent tracks. A small flex toolbar balances the title with a search action, while each card uses regular block flow for its heading and summary. Keeping each relationship local makes resizing easier to reason about. This is an original layout project using the source lesson’s techniques for a sidebar, a header, hover tooltips and consistent previews.

## Make a preview component

Each preview has an image region plus a text region. The image wrapper is positioned so the duration badge is anchored to its own corner. The cover uses a fixed aspect ratio and object-fit. This keeps tracks aligned even if a later photo arrives in a portrait shape. Body text uses a readable line length and inner spacing. The cards in this exercise are reading previews; their headings and summaries contain enough information to identify each resource without relying on a picture.

Responsive supplements. On smaller screens reduce wide card tracking from three columns to two and then to one. Switch the outer layout to one column first, so the navigation sits above the cards. Check whether text still fits at a width of 360 CSS pixels. Move each breakpoint based on available space for the actual content.

## Make the tooltip available on focus

The demo’s Help link leads to the guide area. Its label names the destination even when the tooltip is hidden. The tooltip is placed inside a relatively positioned wrapper and absolutely placed below the link. Show it on wrapper hover or focus-within. Transform can offset a centered tooltip by half its own width; for a control on the right edge, aligning the tooltip to that edge avoids clipping. At narrow widths the masthead supplies the containing block instead, so the tooltip opens below the entire header and clears the search input.

Supplement for accessibility. The tooltip text is optional clarification and is associated with the Help link using aria-describedby. Reach the link with Tab and follow it with Enter. Important guidance also appears in the guide, where readers reach it without relying on hover. Touch and keyboard use need independent checks. A rich interactive popup would need additional keyboard and dismissal behavior beyond this CSS lesson.

## Field Notes catalog

**Run** Open `index.html`; compare the 1024px, 700px and 360px views. Tab into Help, then follow it.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/16-catalog-project/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Field Notes catalog</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="masthead">
    <a class="brand" href="#resources">Field Notes</a>
    <label class="search">Find a resource <input type="search" placeholder="Try river depth"></label>
    <span class="help">
      <a href="#guide" aria-describedby="help-tip">Help</a>
      <span class="tip" id="help-tip">Read how to use this catalog</span>
    </span>
  </header>
  <div class="shell">
    <nav class="categories" aria-label="Catalog sections">
      <a href="#resources"><span aria-hidden="true">◆</span> Resources</a>
      <a href="#guide"><span aria-hidden="true">●</span> Guide</a>
    </nav>
    <main id="resources">
      <h1>Field resources</h1>
      <section class="gallery" aria-label="Reading previews">
        <article>
          <div class="cover">
            <img src="../assets/river-bend.png" width="320" height="180" alt="">
            <span>6 min</span>
          </div>
          <h2>Read the river</h2>
          <p>Measure the water at three marked points.</p>
        </article>
        <article>
          <div class="cover">
            <img src="../assets/river-bend.png" width="320" height="180" alt="">
            <span>4 min</span>
          </div>
          <h2>Check trail conditions</h2>
          <p>Look for closures before starting a loop.</p>
        </article>
        <article>
          <div class="cover">
            <img src="../assets/river-bend.png" width="320" height="180" alt="">
            <span>8 min</span>
          </div>
          <h2>Record a sighting</h2>
          <p>Note where and when animals appear.</p>
        </article>
      </section>
      <section id="guide">
        <h2>Guide</h2>
        <p>Review the previews and write down one activity for your visit. The search field is a layout sample.</p>
      </section>
    </main>
  </div>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/16-catalog-project/styles.css)

```css
* { box-sizing: border-box; }
body { margin: 0; background: #f4f7f2; color: #223c32; font-family: system-ui, sans-serif; }
.masthead {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 12px 20px;
  color: white;
  background: #204a3e;
}
.masthead a { color: inherit; }
.brand { font-size: 1.2rem; font-weight: 700; }
.search { flex: 1; min-width: 0; max-width: 340px; }
.search input { width: 100%; margin-top: 4px; padding: 6px 8px; font: inherit; }
.help { position: relative; margin-left: auto; }
.tip {
  display: none;
  position: absolute;
  top: 100%;
  right: 0;
  z-index: 1;
  width: 12rem;
  padding: 8px;
  border-radius: 6px;
  color: white;
  background: #294b42;
}
.help:hover .tip, .help:focus-within .tip { display: block; }
.shell {
  display: grid;
  grid-template-columns: 150px minmax(0, 1fr);
  gap: 20px;
  max-width: 1100px;
  margin-inline: auto;
  padding: 20px;
}
.categories { display: flex; flex-direction: column; gap: 8px; }
.categories a { border-radius: 6px; padding: 8px; background: #dceadf; color: #1b493b; }
.gallery { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.gallery article { border: 1px solid #afc3b6; border-radius: 10px; overflow: hidden; background: white; }
.cover { position: relative; }
.cover img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; }
.cover span { position: absolute; right: 8px; bottom: 8px; padding: 3px 6px; background: #203930; color: white; }
.gallery h2 { margin: 12px 12px 5px; font-size: 1.1rem; }
.gallery p { margin: 0 12px 12px; line-height: 1.45; }
a:focus-visible, input:focus-visible { outline: 3px solid #b06a21; outline-offset: 3px; }
@media (max-width: 800px) {
  .shell { grid-template-columns: minmax(0, 1fr); }
  .categories { flex-direction: row; flex-wrap: wrap; }
  .gallery { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 480px) {
  .masthead { position: relative; flex-wrap: wrap; }
  .help { position: static; }
  .tip { right: 20px; }
  .gallery { grid-template-columns: minmax(0, 1fr); }
}
```

<!-- /course:listings -->

Outer and inner grids set independent tracks. The sidebar switches its flex direction at 800px. `.cover` and `.help` establish separate containing blocks for durations and the wide tooltip. In the narrow layout, .masthead anchors the tooltip below the header.

**Expected** Three, two, then one card per row. The Help text appears on hover and keyboard focus without pushing the catalog below it. Both navigation links go to local sections.

**Demonstrate** Keep Help focused while switching from wide to narrow. Check tooltip position, then follow Guide and return to Resources.

**Inspect** Compare grid overlays for `.shell` and `.gallery`. Inspect a badge whose positioned reference is inside the grid item.

**Try it independently** Add another reading preview and see which rows gain a cell at each width.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/16-catalog-project-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Separate page regions from component interiors. Verify each layout at the widths and interaction states its users will encounter.

**Readiness check** Rebuild one card from the markup and stylesheet, then explain how it moves through the outer and inner grids.

1. Why are the page grid and card grid separate containers?
2. Why does absolute positioning suit a small overlay?
3. How can you expose secondary help to more than pointer users?
