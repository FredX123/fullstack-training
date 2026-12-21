# 17 — Responsive CSS, shorthand, and semantics

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Use grid, write selectors, and inspect computed rules. Know the complete document shell.

**Prepare** Open the briefing at about 360px and 1024px. Locate the banner, the text color on main and the separate priority note.

**Predict** At narrow width, which tracks change? If a priority note sets its own color, will the new main color still reach that note?

## Topics and examples

- [Media queries respond to conditions](#media-queries-respond-to-conditions)
- [Shorthand, inheritance and specificity](#shorthand-inheritance-and-specificity)
- [Markup and comments help readers](#markup-and-comments-help-readers)
- [A responsive trail briefing](#a-responsive-trail-briefing)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[06:07:46](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=22066s)–[06:30:21](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=23421s) · Source lesson 17.

[Outro](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=23421s) · 06:30:21–06:31:15.

</details>

<!-- /course:video -->

## Media queries respond to conditions

A media query wraps rules that apply when a condition such as `(min-width: 680px)` is true. It changes which rules participate in the cascade. Width refers to the layout viewport in CSS pixels. A breakpoint is a content decision. Shrink the browser until the text, cards or toolbar become crowded, then choose a width at which a different layout has enough room. Mobile-first CSS gives the narrow behavior to the base rules and adds roomier arrangements as the viewport grows.

A viewport tag makes mobile widths meaningful. Use responsive DevTools to test a few widths on either side of a breakpoint. Also check ordinary browser resizing, text zoom and real touch devices when available. Watch for horizontal scrolling, clipped content and visual order that differs from reading or focus order. A good layout lets labels wrap and reserves an honest amount of space for long content.

## Shorthand, inheritance and specificity

A shorthand sets its component properties together. The four-value padding form follows clockwise order starting at top. The two-value form sets vertical then horizontal. `border: 1px solid green` groups width, style and color. Shorthands can reset omitted components to initial values. For example, a later `background: white` can clear an earlier background-image. Use a longhand when you only intend to change a specific component.

Inheritance supplies values for properties such as color and many font settings when the element needs an inherited value. Padding and margin do not inherit by default. An inherited color is separate from two rules directly competing on the element. First decide which selectors match the element, which media conditions apply and which cascade precedence they use. For normal rules of the same origin, importance and layer, compare specificity in order. IDs outrank classes, attributes and pseudo-classes, which outrank type names. A tie is decided by order. In the demo `.briefing .priority` wins over `.priority`. A directly declared class on the priority note also beats the color it could otherwise inherit from main.

## Markup and comments help readers

Use header for introductory information, nav for meaningful navigation, main for the primary content, and article for self-contained resources. Keep heading levels coherent so readers can scan the content outline. Semantics communicate structure, while CSS chooses the visual style. A div remains useful for generic groups.

Write an HTML comment with `<!-- ... -->` and a CSS comment with `/* ... */`. Comment a reason when the code alone cannot explain the choice. Use documentation and small experiments to extend the course. For an unexpected rule, build a small page that isolates a single selector, property or box, then inspect the result. The source outro points toward continued learning. A concrete next step is making one earlier chapter demo more readable at narrow widths and explaining what you changed.

## A responsive trail briefing

**Run** Open `index.html` at 360px, then compare 679px, 680px and 1024px.

<!-- course:listings -->

**index.html** [Open canonical source](../examples/17-responsive-and-cascade/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A responsive trail briefing</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="banner"><strong>Field station updates</strong></header>
  <main class="briefing">
    <h1>Trail briefing</h1>
    <!-- Keep each observation independently readable in the one-column view. -->
    <div class="notes">
      <article><h2>River path</h2><p>Stay clear of the lower dock today.</p></article>
      <article class="priority"><h2>West trail</h2><p>Use the marked detour.</p></article>
    </div>
    <p>Bring a notebook before walking the route.</p>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/17-responsive-and-cascade/styles.css)

```css
body { margin: 0; font-family: system-ui, sans-serif; }
.banner { padding: 10px 18px; background: #214b3e; color: white; }
.briefing { max-width: 62rem; margin-inline: auto; padding: 16px; color: #284c3e; }
.notes { display: grid; gap: 12px; }
.notes article { padding: 12px 16px; border: 1px solid #8fac9e; }
.briefing .priority { color: #732d12; }
.priority { color: #285c76; }
/* Two tracks give each heading room after this point. */
@media (min-width: 680px) {
  .notes { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .briefing { padding: 24px 32px; }
}
```

<!-- /course:listings -->

The base notes grid defaults to one column. The matching media rule adds two tracks and more main padding. The final `.priority` declaration loses to the more specific selector before it.

**Expected** The layout changes from one track to two at 680px. Most text inherits green; the priority article and its text remain rust-colored.

**Demonstrate** Disable the more specific priority rule to show blue, then disable the weaker one to show inherited green. Compare the Styles and Computed panels.

**Inspect** Check 679px and 680px. Inspect the track list and padding longhands. Validate which declaration supplies the computed color at both widths.

**Try it independently** Replace the two-value padding with equivalent four-value padding. Then vary one side and verify only that side changes.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/17-responsive-and-cascade-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Use media queries to adapt space, shorthands knowingly, and DevTools to separate matched selectors from inheritance. Mark up regions by their purpose.

**Readiness check** Explain a color and layout change with one media result, one specificity result and one inheritance result.

1. Why can the earlier of two selectors win?
2. What do two and four padding values mean?
3. Which changes when a media query switches on, the CSS cascade or the HTML?
