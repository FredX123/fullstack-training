# HTML and CSS quick reference

[Course index](../../README.md) · [Markup](#markup) · [Cascade](#cascade) · [Layout](#layout) · [Debugging](#debugging)

## Markup

| Job | Syntax | What to check |
| --- | --- | --- |
| Navigate | `<a href="map.html">Trail map</a>` | The path starts at the HTML file. Use descriptive link text. |
| Act | `<button type="button">Preview</button>` | The browser supplies keyboard interaction. A plain button has no application action by itself. |
| Display an image | `<img src="map.png" alt="Trail map showing two routes">` | Use `alt=""` for purely decorative images. Preserve the aspect ratio unless deliberately cropping. |
| Label a control | `<label for="query">Find a trail</label>` | Match `for` to the input's unique `id`. Placeholder text can disappear. |
| Load CSS | `<link rel="stylesheet" href="styles.css">` | Put it in `head`. Check spelling and path case. |

Use a doctype, `html lang="en"`, UTF-8, a clear tab title, a viewport meta tag, and a body with one primary `main`. Use sections or articles when they help describe the content; use a simple `div` for layout-only grouping.

## Cascade

| Feature | Read it as |
| --- | --- |
| `.card p` | A paragraph anywhere inside a card |
| `.card > p` | A paragraph that is a direct child of a card |
| `.save:hover` | An element with class save while pointed at |
| `.save:focus-visible` | A focus indicator is appropriate for the current interaction |
| `padding: 8px 12px` | 8 vertically and 12 horizontally |
| `margin: 4px 8px 12px 16px` | Top, right, bottom, left |
| `transition: background-color .2s` | Interpolate background color for 0.2 seconds on change |

When inspecting ordinary author styles, first eliminate nonmatching selectors and inactive media queries. Compare specificity among competing rules of the same precedence. When they tie, later order wins. Inheritance supplies values for some properties such as color when a child has no winning declaration of its own. Font-related inheritance and box geometry are separate concerns.

## Layout

| Symptom or goal | Feature to consider |
| --- | --- |
| Separate content groups vertically | Block flow and margin or grid gap |
| Keep emphasis inside a sentence | Inline `strong`, `em` or `span` |
| Give an inline box a width | `display: inline-block` |
| Build a row with flexible pieces | `display: flex`, basis, growth and shrinkage |
| Define consistent rows and columns | `display: grid`, tracks using pixels or `fr` and `gap` |
| Pin top bar | `position: fixed` with insets and reserved flow space |
| Place a badge on one card | Positioned card and absolutely positioned badge |
| Change tracks at narrow widths | A media query or an adaptive grid track definition |

For predictable boxes, try `box-sizing: border-box`. The declared width then includes content, padding, and border. Margin stays outside. `gap` belongs on the grid or flex container. Fixed and absolute boxes leave normal flow.

## Debugging

1. Confirm the intended file loaded and has the expected markup in Elements.
2. Select the element that owns the visual issue. Find the rule in Styles and the used value in Computed.
3. Check box dimensions, track widths, and which parent establishes layout or positioning.
4. Disable just one declaration, observe what changes, then edit the source and reload.
5. Resize, zoom, and Tab through the page. Verify no key content is hidden and that focus is clear.
