# Complete HTML and CSS textbook

[Course index](../README.md) · [First-time setup](../SETUP.md) · [Quick reference](HTML_CSS_Quick_Reference.md)

## Contents

- [01 HTML elements, buttons, and links](#01--html-elements-buttons-and-links)
- [02 CSS selectors, declarations, and buttons](#02--css-selectors-declarations-and-buttons)
- [03 Hover, transitions, and shadows](#03--hover-transitions-and-shadows)
- [04 DevTools and the CSS box model](#04--devtools-and-the-css-box-model)
- [05 Text hierarchy and inline styling](#05--text-hierarchy-and-inline-styling)
- [06 HTML document structure and style files](#06--html-document-structure-and-style-files)
- [07 Images and text inputs](#07--images-and-text-inputs)
- [08 Block, inline, and inline-block](#08--block-inline-and-inline-block)
- [09 Grouping content with div](#09--grouping-content-with-div)
- [10 Breaking cards into nested layouts](#10--breaking-cards-into-nested-layouts)
- [11 Grid tracks and card collections](#11--grid-tracks-and-card-collections)
- [12 Flexbox sizing and alignment](#12--flexbox-sizing-and-alignment)
- [13 Independent axes in nested flexboxes](#13--independent-axes-in-nested-flexboxes)
- [14 Fixed positioning and stacking](#14--fixed-positioning-and-stacking)
- [15 Absolute positioning and containing blocks](#15--absolute-positioning-and-containing-blocks)
- [16 Finish a resource catalog](#16--finish-a-resource-catalog)
- [17 Responsive CSS, shorthand, and semantics](#17--responsive-css-shorthand-and-semantics)

## 01 — HTML elements, buttons, and links


[Course index](../README.md) · [Topics and examples](#01-topics-and-examples) · **[Student worksheet](#01-student-worksheet)**


**Prerequisites** Know how to create and save a plain-text file. No prior coding is needed.

**Prepare** Open the welcome page and its companion `hours.html` in editor tabs. Keep a blank practice file ready for changing the link.

**Predict** The first paragraph contains several spaces in its source. How many will you see between words? What changes when you select the opening-hours link?

### 01 Topics and examples

- [How markup becomes a page](#01-how-markup-becomes-a-page)
- [Buttons and links have different jobs](#01-buttons-and-links-have-different-jobs)
- [A document can begin small](#01-a-document-can-begin-small)
- [Field station welcome](#01-field-station-welcome)
- [Recap and interview practice](#01-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[00:01:02](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=62s)–[00:17:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=1062s) · Source lesson 1.

[Introduction](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=0s) · 00:00:00–00:01:02.

</details>


### 01 How markup becomes a page

HTML identifies what each part of a page means. When the browser reads the file, it turns markup into a document tree. A paragraph node contains text and can contain another element such as emphasis. What the Elements panel shows is this parsed tree. The browser may repair a missing or misplaced end tag, so a page that looks plausible can still have the wrong tree.

An opening tag such as `<p>` starts the element. Its closing tag `</p>` ends it. Text between them is its content. Nest in reverse order of opening, as in `<p>Bring a <strong>notebook</strong>.</p>`. Indent to make the nesting visible to a reader. In ordinary text the browser collapses runs of HTML spaces and newlines. Use a new paragraph for a new thought. The browser applies its own default styles to paragraphs, headings, links and controls.

### 01 Buttons and links have different jobs

A link names a destination through its `href` attribute. The browser resolves a relative URL against the document location. `hours.html` means a named file beside the welcome page. An absolute URL starts with a scheme such as `https:` and gives the complete destination. Use descriptive link text so the destination makes sense out of context. `target="_blank"` asks for a new browsing context. Let the reader know when a new tab is expected.

A native `button` is an action control. It can receive keyboard focus, has a default appearance, and can be activated with Space or Enter. On this page no application action is attached to it. `type="button"` records that it is an ordinary push button, a distinction that matters when it is later placed in a form. Choose the element by its job and style it afterward.

### 01 A document can begin small

The opening doctype selects standards mode. The short head supplies metadata and a tab title. The visible content belongs in the body. These few lines are a reusable shell. Chapter 6 explains what each line does and how to attach a separate stylesheet. For now, compare the file name, the browser tab title, and the visible main heading. Each has a different purpose.

### 01 Field station welcome

**Run** Open `index.html` in a browser, then follow the opening-hours link and return from that page.


**index.html** [Open canonical source](../examples/01-html-basics/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Field station welcome</title>
</head>
<body>
  <h1>Field station</h1>
  <p>Borrow    a <strong>notebook</strong> before you leave.</p>
  <a href="hours.html">Read the opening hours</a>
  <button type="button">Preview stamp</button>
</body>
</html>
```

**hours.html** [Open canonical source](../examples/01-html-basics/hours.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Opening hours</title>
</head>
<body>
  <h1>Opening hours</h1>
  <p>Saturday, 9 am to noon.</p>
  <a href="index.html">Return to the field station</a>
</body>
</html>
```


The strong element emphasizes only one word. `href` supplies the destination and the text between the anchor tags supplies its visible label. The hours page has a reciprocal relative link.

**Expected** A heading, a spaced paragraph, an underlined link and a browser-styled button appear. The link loads the sibling page in the current tab.

**Demonstrate** Break `hours.html` by adding one character to the link path. Compare a real path failure with clicking the button, then restore the link.

**Inspect** Select the paragraph in Elements and find `strong` as its child. Compare source whitespace with its visible rendering.

**Try it independently** Add a second paragraph with a new observation. Decide whether any word deserves emphasis.


### 01 Student worksheet

**[Open the student worksheet](../exercises/01-html-basics-practice.md)**


### 01 Recap and interview practice

HTML marks up the document’s structure. Choose links for destinations and buttons for actions. Nest elements correctly and use attributes for information such as a path.

**Readiness check** Build two files, link one to the other and explain what the browser does when it resolves the destination.

1. How is an attribute different from an element's text content?
2. When would you use a button instead of a link?
3. Why can correct indentation still give you the wrong page structure?

## 02 — CSS selectors, declarations, and buttons


[Course index](../README.md) · [Topics and examples](#02-topics-and-examples) · **[Student worksheet](#02-student-worksheet)**


**Prerequisites** Recognize opening and closing tags and add a class attribute to an element.

**Prepare** Open `index.html` and `styles.css` in the same example folder. Find both button classes before opening the demo in the browser.

**Predict** Both controls are buttons. If their text changes, will the background color move with the label or stay with the class?

### 02 Topics and examples

- [Read a CSS rule](#02-read-a-css-rule)
- [Layer a shared style and a variant](#02-layer-a-shared-style-and-a-variant)
- [Color and shape](#02-color-and-shape)
- [Two station actions](#02-two-station-actions)
- [Recap and interview practice](#02-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[00:17:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=1062s)–[00:44:39](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=2679s) · Source lesson 2.

</details>


### 02 Read a CSS rule

CSS rules describe how the browser should present elements. In `.primary { background-color: #236b57; }`, the selector before the opening brace finds matching elements. Inside the braces, `background-color` names the property and the color is its value. The colon separates property from value and the semicolon ends a declaration. Use one declaration per line while learning. A missing brace can change how the browser parses the following rules.

A type selector such as `button` matches every button. A class selector such as `.primary` matches any element whose class list includes primary. The period belongs in the CSS selector. The HTML attribute contains the plain class name. Space-separated names let a single element share common rules and acquire a variant. Visible button text is independent of the class.

### 02 Layer a shared style and a variant

The demo uses a shared class for geometry and a separate class for each appearance. Start by identifying which rules should apply to both actions. Use a darker fill for the main action and an outline for the secondary action. The label communicates the action even if someone cannot distinguish the colors.

During normal author styling, a class selector outranks a type selector for the same property. Rules apply property by property. A rule that wins for background has no effect on padding unless it declares padding too. When two matching rules of equal specificity compete, the later declaration wins. If a style does not appear, locate the matching rules in Elements before adding more selectors.

### 02 Color and shape

An RGB color combines red, green and blue channels. `rgb(35, 107, 87)` has the same channel values as `#236b57`. Each pair of hex digits encodes a value from 0 to 255. Rounded corners come from `border-radius`. A larger radius curves more of each corner and an oversized radius on a short rectangle gives a pill shape. Border width, style and color can be set in one declaration such as `border: 1px solid #236b57`. A border style such as solid makes the edge paint.

### 02 Two station actions

**Run** Open `index.html` beside `styles.css`. The stylesheet link in the head loads the companion file.


**index.html** [Open canonical source](../examples/02-css-basics/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Two station actions</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Visit the station</h1>
  <button class="action primary" type="button">Reserve a spot</button>
  <button class="action secondary" type="button">View details</button>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/02-css-basics/styles.css)

```css
body {
  font-family: system-ui, sans-serif;
  margin: 2rem;
}
.action {
  padding: 8px 14px;
  border: 1px solid #236b57;
  border-radius: 7px;
  font: inherit;
  cursor: pointer;
}
.primary {
  background-color: rgb(35, 107, 87);
  color: white;
}
.secondary {
  background-color: white;
  color: #174c3d;
}
```


Both buttons match `.action`, which gives them equal padding and border width. Each matches only one variant. `font: inherit` aligns their type with the page font.

**Expected** A filled green action and an outlined action sit beside each other when there is room. Both have the same border thickness and corner curve.

**Demonstrate** Swap only the labels, reload, then swap the variant classes. Ask what the selector can see.

**Inspect** Look at the matched `.action` and variant rules. Compare the computed color to the representation in the source.

**Try it independently** Change the shared radius to `20px` and predict which corners change.


### 02 Student worksheet

**[Open the student worksheet](../exercises/02-css-basics-practice.md)**


### 02 Recap and interview practice

Selectors connect presentation to the document tree. Use a shared class for common rules and a variant for differences. A declaration works only when it parses and applies.

**Readiness check** Given two buttons and one stylesheet, change the color of only one without adding an inline style.

1. What do the dot, colon and semicolon do in a CSS rule?
2. What determines the winner when two declarations apply to the same property?
3. When would a shared class be preferable to duplicate declarations?

## 03 — Hover, transitions, and shadows


[Course index](../README.md) · [Topics and examples](#03-topics-and-examples) · **[Student worksheet](#03-student-worksheet)**


**Prerequisites** Read class selectors, colors and border declarations.

**Prepare** Open the example in a browser with a mouse and keyboard. Keep the Styles panel ready to force `:hover` and `:active`.

**Predict** If the transition is written only under `:hover`, what will happen when the pointer leaves?

### 03 Topics and examples

- [State selectors](#03-state-selectors)
- [Motion and shadow](#03-motion-and-shadow)
- [A trail link with feedback](#03-a-trail-link-with-feedback)
- [Recap and interview practice](#03-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[00:44:39](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=2679s)–[01:03:10](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=3790s) · Source lesson 3.

</details>


### 03 State selectors

A pseudo-class matches when something about an element is true. `:hover` describes pointing at it. `:active` can apply while the user presses it. When both apply, both rules compete for the same properties. Put the pressed rule later when its color should win over hover at equal specificity. Touch users may never hover or may see a temporary hover state. Keep the control's identity and purpose in its ordinary state.

Opacity changes how the browser composites an element and its contents as a group. Lower opacity makes the text, border and background translucent together. Change just the background color when you want the text to keep its contrast. Use `:focus-visible` as a keyboard-friendly supplement. Keep the native focus indicator or supply a clear replacement that leaves the control readable.

### 03 Motion and shadow

A transition interpolates a supported property between two computed values. In the base rule it works on entry and exit. List properties intentionally so layout changes are not animated by surprise. The destination value comes from the matching state or base rule. Transition durations describe time, and an easing function controls how progress varies within that time.

A box shadow takes horizontal offset, vertical offset, blur, and color, with spread also available. A shadow with zero horizontal offset and positive vertical offset appears below the box. Blur spreads a soft edge and shadow does not reserve layout space. Supplement for motion sensitivity. Use a reduced-motion media query to remove decorative transitions when the browser reports that preference.

### 03 A trail link with feedback

**Run** Open `index.html`. Move the pointer onto and off the link, press and hold it briefly, then use Tab from a fresh load.


**index.html** [Open canonical source](../examples/03-interaction-states/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A trail link with feedback</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1 id="plan">Riverside loop</h1>
  <p><a class="trail" href="#distance">Read loop details</a></p>
  <h2 id="distance">Distance</h2>
  <p>Four kilometres from the station.</p>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/03-interaction-states/styles.css)

```css
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
}
.trail {
  display: inline-block;
  padding: 8px 12px;
  border-radius: 8px;
  background: #195a48;
  color: white;
  text-decoration: none;
  transition: background-color 180ms ease, box-shadow 180ms ease;
}
.trail:hover {
  background-color: #28765e;
  box-shadow: 0 4px 9px rgb(0 0 0 / 25%);
}
.trail:active {
  background-color: #0a372a;
}
.trail:focus-visible {
  outline: 3px solid #8c3d09;
  outline-offset: 3px;
}
@media (prefers-reduced-motion: reduce) {
  .trail {
    transition: none;
  }
}
```


The base rule declares the transition. Hover adds a shadow below the link. The later active rule darkens the background while pressed. Keyboard focus paints an outline outside the border.

**Expected** The color eases in both directions. Pressed color is darker. Enter on the focused link moves to the Distance heading.

**Demonstrate** Temporarily move the transition declaration into the hover rule and compare entry and exit side by side.

**Inspect** Force `:hover` and `:active` together, then examine which background color wins. Compare the box dimensions before and after the shadow.

**Try it independently** Change the vertical shadow offset from `4px` to `0` and explain the visual result.


### 03 Student worksheet

**[Open the student worksheet](../exercises/03-interaction-states-practice.md)**


### 03 Recap and interview practice

State selectors match conditions. A base transition can animate both directions, while shadows and outlines paint without making the element wider.

**Readiness check** Show pointer, pressed and visible keyboard focus states and explain the winner when two states apply.

1. Why is it common to set a transition on the base rule?
2. How does opacity differ from alpha in a background color?

## 04 — DevTools and the CSS box model


[Course index](../README.md) · [Topics and examples](#04-topics-and-examples) · **[Student worksheet](#04-student-worksheet)**


**Prerequisites** Recognize declarations, CSS lengths and borders, and know where to open DevTools.

**Prepare** Have the two trail tags visible with the Computed box-model diagram. Be ready to distinguish CSS pixels from the screenshot's physical pixels.

**Predict** Both tags declare a width of 160px. Which one will occupy 188px from border edge to border edge?

### 04 Topics and examples

- [The four edges of a box](#04-the-four-edges-of-a-box)
- [Spacing and alignment](#04-spacing-and-alignment)
- [Inspect the used dimensions](#04-inspect-the-used-dimensions)
- [Measure two trail tags](#04-measure-two-trail-tags)
- [Recap and interview practice](#04-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[01:03:10](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=3790s)–[01:17:30](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=4650s) · Source lesson 4.

</details>


### 04 The four edges of a box

The browser allocates a rectangular area for an element. The content area holds its text or children. Padding is space between content and border. Border bounds that padded area and can be visible. Margin is outside the border and separates this box from other boxes. A background commonly paints through padding and under the border. Margin is transparent.

For `content-box`, a width of 160px, two 12px padding edges and two 2px borders produce a border-box width of 188px. For `border-box`, that same width declaration caps the border box at 160px and leaves 132px for content. Margin stays outside either calculation. This matters for a column of cards that should share a width even when their inner spacing differs.

### 04 Spacing and alignment

Use padding to enlarge the clickable area of a control without forcing its text into a fixed height. Text can wrap or grow under zoom. A fixed height can clip larger text when line height and padding no longer fit. Add spacing between controls with margin or, in flex/grid, a container gap. Some vertical margins of adjoining blocks collapse in normal flow. The inline-block tags here do not demonstrate margin collapse.

Inline content is arranged in line boxes which have a text baseline. Inline-block boxes can align to the baseline or another alignment point. `vertical-align: top` on both tags aligns their tops even if one contains an extra text line. It works in inline layout and on table cells. Flex and grid provide their own alignment properties.

### 04 Inspect the used dimensions

Select a tag in Elements. Styles shows authored rules and overridden declarations. Computed shows values after the cascade and a diagram for margin, border, padding and content. Editing Styles is temporary and vanishes after reload. Transfer a working edit into the actual stylesheet. For hex notation, `#4a665e` consists of three channel pairs and can be inspected alongside the browser's computed color.

### 04 Measure two trail tags

**Run** Open `index.html` at a width large enough to see both tags on the same line.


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


Both tags match `.tag`. The variant classes change the reference edge of width only. The first tag deliberately contains a line break to reveal top alignment.

**Expected** The first tag is 188 CSS pixels across its outside border edge and the second is 160. Both start at the same height.

**Demonstrate** Toggle the first tag's box-sizing in Styles and ask which layer absorbs the 28px change.

**Inspect** Read the computed box-model diagram for each tag. The margin is an extra 10px to the right of the border.

**Try it independently** Increase horizontal padding by 4px on both sides and predict both new widths.


### 04 Student worksheet

**[Open the student worksheet](../exercises/04-box-model-practice.md)**


### 04 Recap and interview practice

Width refers to either the content edge or border edge according to box-sizing. Padding is inside the border and margin is outside it.

**Readiness check** Calculate an observed border width given declared width, side padding and borders, then prove it in DevTools.

1. How does border-box affect a 200px-wide box with 10px horizontal padding?
2. Which property adds clickable space to a button? Why?

## 05 — Text hierarchy and inline styling


[Course index](../README.md) · [Topics and examples](#05-topics-and-examples) · **[Student worksheet](#05-student-worksheet)**


**Prerequisites** Understand CSS selectors, inline text, and margins and padding.

**Prepare** Open the same report at normal width and in a narrow window. Locate the inline span and the source attribution before class.

**Predict** If the report body gets narrower, will the line breaks move? Which text keeps its special formatting as lines reflow?

### 05 Topics and examples

- [Type choices show structure](#05-type-choices-show-structure)
- [Wrap, align, and style part of a line](#05-wrap-align-and-style-part-of-a-line)
- [A readable field report](#05-a-readable-field-report)
- [Recap and interview practice](#05-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[01:17:30](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=4650s)–[01:52:18](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=6738s) · Source lesson 5.

</details>


### 05 Type choices show structure

Start with headings and paragraphs that describe the content. Then create a visual hierarchy. Give the title a larger, heavier treatment. Use a smaller size for dates and labels, with strong enough contrast to remain readable. The exact typeface changes across machines when a font stack begins with `system-ui`. The browser tries each family in order and uses a generic fallback if the preferred family is unavailable. Wrap a multi-word family name in quotes.

`font-size` controls the size of the letters and affects how much text fits. `font-weight` requests a weight the font may provide. `font-style: italic` requests slanted text. A unitless `line-height: 1.55` multiplies each element's own font size, so the same setting supports headings and body text at different sizes. Spacing between paragraphs belongs to margins. Those margins do not change the space between lines within a paragraph.

### 05 Wrap, align, and style part of a line

The browser breaks normal text into line boxes according to available width and permitted break points. A narrower measure can improve reading, subject to enough room for long words. A max width in `ch` uses a font-derived unit roughly related to the width of a zero. It gives an approximate reading measure, with actual character counts varying by font and language.

`text-align` changes how inline content sits inside a block. Centering the text inside an element does not move the element itself. Use a span when part of a sentence needs purely visual treatment, and a meaningful element such as `strong` when the emphasized meaning matters. The span remains part of the same line and can wrap naturally. Use an actual link for navigation and keep visible link cues. Reserve line breaks for meaningful line boundaries. Allow ordinary prose to wrap on its own.

#### 05 Characters that need references

HTML character references let a character be written without confusing it with markup. Write `&lt;` to display a less-than sign and `&amp;` for a literal ampersand in ambiguous text. A numeric reference such as `&#183;` represents the same middle dot that you can type directly in a UTF-8 file. `&nbsp;` is a nonbreaking space. Use it when adjacent words should remain together, such as a number and short unit. Use CSS for deliberate spacing instead of adding a stack of nonbreaking spaces.

### 05 A readable field report

**Run** Open the report and narrow the browser until the title wraps.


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


`.report` sets the reading measure and line height for its descendants. The title overrides line height for its larger type. The inline span marks a place phrase. The notice uses centered text and padding.

**Expected** The title leads, the byline is smaller and italic, and the pale notice center-aligns its text. Text wraps without manual line breaks.

**Demonstrate** Double the title's letter count and compare line-height and wrapping at two widths.

**Inspect** Compare computed font-size and line-height on the title and body paragraph. Find the inherited `color` and which element supplied it.

**Try it independently** Change the report measure to 36ch and see whether the text uses more lines at the same window width.


### 05 Student worksheet

**[Open the student worksheet](../exercises/05-text-styles-practice.md)**


### 05 Recap and interview practice

Type hierarchy gives readers landmarks. Unitless line height is reusable, spans style part of a sentence, and a responsive measure lets the browser wrap text.

**Readiness check** Explain the difference between font size, line height and paragraph margin while inspecting the actual page.

1. When would you use `span`, `em`, or `strong`?
2. What does a unitless line-height multiply?
3. How does the browser choose a font from a stack?

## 06 — HTML document structure and style files


[Course index](../README.md) · [Topics and examples](#06-topics-and-examples) · **[Student worksheet](#06-student-worksheet)**


**Prerequisites** Understand elements, paths and CSS declarations. Recognize links in a browser.

**Prepare** Open `index.html`, `night.html` and `styles.css`. Compare document titles in separate browser tabs.

**Predict** If you remove the stylesheet link from the night page, will the day page change too? What stays visible on the night page?

### 06 Topics and examples

- [Separate metadata and content](#06-separate-metadata-and-content)
- [Share styles by linking a file](#06-share-styles-by-linking-a-file)
- [A two-page observation log](#06-a-two-page-observation-log)
- [Recap and interview practice](#06-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[01:52:18](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=6738s)–[02:11:08](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=7868s) · Source lesson 6.

</details>


### 06 Separate metadata and content

A whole HTML document declares `<!doctype html>` to request modern standards mode. It goes before the root `html` element. The language on that root helps assistive tools select pronunciation. The `head` supplies data about the page. Set UTF-8 early so the browser interprets characters correctly. The viewport meta tag sets mobile layout width to the device width and uses an initial zoom of 1. The title appears in the tab and bookmarks. The body holds the material you read or interact with.

A browser can create missing head and body tags during parsing. Seeing both in DevTools does not prove you authored them. Keep the complete shell in the file for clarity and to have an obvious place for metadata and links. Inspect View Source when you need to compare the original file with the repaired document tree.

### 06 Share styles by linking a file

An internal `style` block applies to the document that contains it. An external stylesheet can be shared by several pages. Put `link rel="stylesheet"` in the head. `href` is relative to the HTML file location. If a CSS rule later loads an image through `url(...)`, that path instead starts at the stylesheet location. Case differences can appear to work on a local system that ignores case and then fail elsewhere. Write filenames and paths consistently.

The browser first loads HTML, then discovers stylesheet references and applies their matching rules. If a shared style seems missing, inspect the link's resolved URL, check that the actual file ends in .css, and confirm the selectors target this page's classes. Repair the path before tweaking colors. General site preferences such as font can live in one shared stylesheet. An externally hosted font adds a separate resource request. This example uses a system font stack. For offline use of a custom font, obtain permission to distribute its files, serve a local font, and provide a fallback.

#### 06 Use a web font deliberately

A hosted font provider typically gives you a stylesheet link for particular families and weights. Add the provider's link in the head, then name the font in a CSS stack. Choose only the weights you plan to use and verify the actual font in DevTools. A downloaded stylesheet can still fail to load the font files it references. The same principle applies to a Live Server editor extension or the optional local server. Serving the document over HTTP can make request failures easier to inspect. For these local files, saving and reloading is sufficient.

### 06 A two-page observation log

**Run** Open `index.html`, follow the companion page link and read both tab titles.


**index.html** [Open canonical source](../examples/06-document-structure/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A two-page observation log</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main class="log">
    <h1>Day observation log</h1>
    <p>Record one daytime observation along the river.</p>
    <a href="night.html">Open the night log</a>
  </main>
</body>
</html>
```

**night.html** [Open canonical source](../examples/06-document-structure/night.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Night observation log</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main class="log">
    <h1>Night observation log</h1>
    <p>Listen for owls after sunset.</p>
    <a href="index.html">Open the day log</a>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/06-document-structure/styles.css)

```css
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
  color: #20352f;
}
.log {
  max-width: 32rem;
  padding: 1rem;
  border: 2px solid #477562;
  background-color: #eff7f1;
}
.log a {
  color: #194d3e;
}
```


`rel` identifies a stylesheet and `href` locates it. Both HTML pages link to the same file. The main landmark is a supplemental semantic choice.

**Expected** Both pages display the same pale panel and font. Their visible headings and tab titles identify the different logs.

**Demonstrate** Rename the night page’s stylesheet reference temporarily. Inspect its unstyled content, correct the path, and refresh both pages.

**Inspect** Show the title and link within the parsed head. Compare source and Elements. If using the optional server, check the stylesheet request in Network.

**Try it independently** Change the shared background on the panel and verify both pages pick up the edit.


### 06 Student worksheet

**[Open the student worksheet](../exercises/06-document-structure-practice.md)**


### 06 Recap and interview practice

A complete shell defines metadata and content locations. Share style rules through an external stylesheet whose path each page can resolve.

**Readiness check** Explain why an incorrect CSS file path leaves the HTML readable and locate the faulty link.

1. What is the difference between title and h1?
2. What information belongs in head?
3. How do relative URLs differ in HTML and CSS?

## 07 — Images and text inputs


[Course index](../README.md) · [Topics and examples](#07-topics-and-examples) · **[Student worksheet](#07-student-worksheet)**


**Prerequisites** Use a relative path and recognize width, height, padding and borders.

**Prepare** Locate `../assets/river-bend.png` from the example folder. Have a narrow browser view and a wide one ready.

**Predict** If a wide image is placed in a square with `object-fit: cover`, which part of the image will be lost? What will clicking the input label do?

### 07 Topics and examples

- [Images have a source and a role](#07-images-have-a-source-and-a-role)
- [Style a text control](#07-style-a-text-control)
- [Field photo and search field](#07-field-photo-and-search-field)
- [Recap and interview practice](#07-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[02:11:08](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=7868s)–[02:25:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=8742s) · Source lesson 7.

</details>


### 07 Images have a source and a role

The image element is void. Use `src` to request the image and `alt` to provide a text alternative. A useful alternative explains the information the image contributes. For a purely decorative image beside equivalent text, use empty alt so assistive tools can skip it. A broken path is easier to diagnose if you compare the document's resolved image URL to the file's exact name.

With a real image width and height recorded in the HTML attributes, the browser can estimate its aspect ratio before loading it. CSS can resize the box. For an undistorted full image, constrain the width and let height be automatic. For a deliberate crop, assign both box dimensions and set `object-fit: cover`. The browser scales the image until both dimensions are covered, then clips the excess. `contain` instead shows the whole image inside the box and may leave empty space. `object-position` chooses which area to keep visible.

### 07 Style a text control

An `input` element with type search is a native text control, also a void element. A label's `for` value points to the input's `id`, so selecting the label focuses the corresponding field. The visible label remains while the user types. A placeholder can show an example and disappears when content is entered. `::placeholder` styles that hint. Supplement for accessibility. Use distinctive focus styling and keep the label when making the control compact.

Apply padding for breathing room, border for its edge and inherited font to fit the page. In the demo, border-box ensures the border and padding fit within the declared width. The demo accepts text locally. A real search results feature would need a data source and additional behavior.

### 07 Field photo and search field

**Run** Open `index.html` and leave the shared image in `examples/assets`. Click the label and type a trail name.


**index.html** [Open canonical source](../examples/07-images-and-inputs/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Field photo and search field</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <h1>Find a river note</h1>
    <img class="photo" src="../assets/river-bend.png" width="320" height="180"
         alt="Illustration of a river winding past pine trees">
    <label for="query">Find by trail name</label>
    <input id="query" type="search" placeholder="For example, Pine Loop">
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/07-images-and-inputs/styles.css)

```css
body {
  margin: 2rem;
  font-family: system-ui, sans-serif;
}
.photo {
  display: block;
  width: min(180px, 100%);
  height: 180px;
  object-fit: cover;
  object-position: 40% center;
  border-radius: 14px;
  background-color: #e5ede9;
}
label {
  display: block;
  margin: 16px 0 4px;
}
input {
  box-sizing: border-box;
  width: min(320px, 100%);
  padding: 8px 12px;
  border: 1px solid #527064;
  border-radius: 8px;
  font: inherit;
}
input:focus-visible {
  outline: 2px solid #28664e;
  outline-offset: 2px;
}
```


The intrinsic image has a 320 by 180 aspect ratio. The CSS requests a 180px-tall crop; width can shrink below 180px. `for` and `id` connect label and input.

**Expected** The wide illustration is cropped into a rounded square when space permits. The input receives focus from its label and typed text replaces the hint.

**Demonstrate** Toggle `object-fit` between cover, contain and fill. Compare empty space and distorted shapes.

**Inspect** Inspect rendered and natural image dimensions. Check the label association and computed input padding.

**Try it independently** Move `object-position` horizontally to favor the right edge and identify what changes in the crop.


### 07 Student worksheet

**[Open the student worksheet](../exercises/07-images-and-inputs-practice.md)**


### 07 Recap and interview practice

Image dimensions belong to the element box, while object-fit controls the artwork inside. A visible label describes the field independently of its current value.

**Readiness check** Demonstrate a crop without stretch and verify that clicking the label focuses the input.

1. What is the difference between cover and contain?
2. When is empty alt appropriate?
3. Why should a text field have a label even with a placeholder?

## 08 — Block, inline, and inline-block


[Course index](../README.md) · [Topics and examples](#08-topics-and-examples) · **[Student worksheet](#08-student-worksheet)**


**Prerequisites** Know the box model and recognize the difference between a paragraph and a span.

**Prepare** Open the current example with DevTools. Find the three display experiments and prepare to resize near the point where the status chips wrap.

**Predict** Which sample shares a line with surrounding text, which starts a new line, and which can accept a fixed width?

### 08 Topics and examples

- [Read the outside of a display box](#08-read-the-outside-of-a-display-box)
- [Lines, alignment, and visibility](#08-lines-alignment-and-visibility)
- [Trail status in normal flow](#08-trail-status-in-normal-flow)
- [Recap and interview practice](#08-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[02:25:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=8742s)–[02:34:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=9298s) · Source lesson 8.

</details>


### 08 Read the outside of a display box

Normal flow lays out elements in document order. A block-level element such as a paragraph starts in a new block and, with an automatic width, normally fills the available inline space. Inline elements such as spans flow inside lines of text. Their words may split across lines as available space changes. Setting width on an ordinary non-replaced inline span has no effect. A replaced inline element such as an image can have its own dimensions, so check the element type before assuming width is ignored.

`display: inline-block` gives a box inline placement and a block-like interior. Its width and height can be sized, and the whole box moves to the next line when it cannot fit. Inline-block is a simple fit for small independent badges. Space between adjacent inline-blocks can come from whitespace in the HTML. That gap is separate from margin and is one reason flex or grid is preferable for precise arrangements of several boxes.

### 08 Lines, alignment, and visibility

Inline boxes sit in line boxes whose height depends on line-height and their contents. Because the default alignment commonly uses the baseline, pictures or chips of differing heights can appear to sit unevenly. When needed, set vertical-align on an inline-block and inspect the line again. A line break caused by the available width is expected behavior and follows the browser's text layout rules.

Use `display: none` when an element should take no layout space and be hidden from ordinary presentation. `visibility: hidden` keeps the box in the layout but hides what it paints. Avoid making assumptions about keyboard focus or assistive behavior by only checking a screenshot. On a control, hiding it affects how users can reach it. For this lesson, keep all three comparison boxes visible so their dimensions can be measured.

### 08 Trail status in normal flow

**Run** Open `index.html`, compare the green regions and slowly narrow the window.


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


The first span receives a width declaration that has no used effect for its non-replaced inline box. The second span occupies its own block. Each chip has a set content width and moves as a unit.

**Expected** The first highlight stays in the sentence. The second fills a separate line. The two bordered boxes can wrap as whole units.

**Demonstrate** Change the chips temporarily to inline and observe how sizing and line breaks change.

**Inspect** Toggle each display declaration in Styles. Elements shows the same tag names while the CSS layout changes.

**Try it independently** Remove the whitespace between the chip tags in the editor, then compare the visible gap at a wide viewport.


### 08 Student worksheet

**[Open the student worksheet](../exercises/08-display-and-flow-practice.md)**


### 08 Recap and interview practice

Block, inline and inline-block describe how a box participates in normal flow. Select display based on placement and sizing needs.

**Readiness check** Predict which span will respect an assigned width while sharing a text line, and verify in the browser.

1. Why might a width rule appear in Styles but have no visible effect?
2. What does inline-block preserve from inline layout?

## 09 — Grouping content with div


[Course index](../README.md) · [Topics and examples](#09-topics-and-examples) · **[Student worksheet](#09-student-worksheet)**


**Prerequisites** Recognize block layout and shared class rules.

**Prepare** Open both cards in Elements and collapse each wrapper to expose the sibling structure.

**Predict** If a border moves from `.card` to `.card p`, how many boxes get borders and which text leaves the original frame?

### 09 Topics and examples

- [Group pieces that belong together](#09-group-pieces-that-belong-together)
- [Compose a reusable card](#09-compose-a-reusable-card)
- [Group reusable observation cards](#09-group-reusable-observation-cards)
- [Recap and interview practice](#09-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[02:34:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=9298s)–[02:46:55](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=10015s) · Source lesson 9.

</details>


### 09 Group pieces that belong together

A div is a generic grouping element. It normally generates a block box and can wrap several related children. A single border or background on the wrapper surrounds the group. Without the wrapper, styling the separate heading and paragraph produces separate boxes. Parent and child relationships also determine how layout progresses. A padding declaration on a wrapper creates breathing space around the group without applying padding to each child.

A div is useful when you need a styling hook without a special document role. Later, when the group represents a complete observation that could stand on its own, an article can communicate that extra meaning. Changing the tag while retaining its class can preserve the visual layout. Select the markup by what the content represents.

### 09 Compose a reusable card

Define one class for shared card qualities and place it on every wrapper. Put special states such as priority on a second class. A descendant selector such as `.card p` scopes paragraph styles inside card wrappers. This can match paragraphs at any nested depth. The child combinator `.card > p` restricts matches to direct children. Use a dedicated class when individual text roles need stable styling even if more nesting is introduced.

Layout boxes are nested. In the demo, the card padding separates inner content from the card boundary. The margin below separates the two wrapper boxes. A background may paint through the padding but never through the margin. Resetting the heading's default margin inside the card makes that internal first gap easier to predict. Inspect which element owns each gap before changing several margins at once.

### 09 Group reusable observation cards

**Run** Open `index.html` and compare the shared card shape and the priority color.


**index.html** [Open canonical source](../examples/09-containers/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Group reusable observation cards</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <h1>Observation board</h1>
    <div class="card">
      <h2>High water</h2>
      <p>The lower dock is partly submerged.</p>
    </div>
    <div class="card priority">
      <h2>Fallen branch</h2>
      <p>Use the path along the meadow.</p>
    </div>
    <p>Updated by the field station team.</p>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/09-containers/styles.css)

```css
body { margin: 2rem; font-family: system-ui, sans-serif; }
.card {
  max-width: 34rem;
  padding: 12px 16px;
  margin-bottom: 12px;
  border: 1px solid #638879;
  border-radius: 10px;
  background: #f2f8f3;
}
.card h2 { margin: 0 0 8px; }
.card p { margin: 0; }
.priority { border-color: #946126; background: #fff5de; }
```


The shared wrapper sets the background and outer boundary. The paragraph beneath both cards does not match `.card p` because it is a sibling of those wrappers.

**Expected** Each card has one frame containing heading and text. Only the second frame is amber. The update line is separate.

**Demonstrate** Move the paragraph in the second card out of the wrapper. Then restore it and duplicate just the whole wrapper.

**Inspect** Hover a wrapper in the Elements tree and identify its actual border and the outside gap.

**Try it independently** Replace one wrapper with `article`, retain its classes and compare appearance and meaning.


### 09 Student worksheet

**[Open the student worksheet](../exercises/09-containers-practice.md)**


### 09 Recap and interview practice

A wrapper turns children into a layout group. Classes make that group reusable, and scoped selectors keep related styles near their component.

**Readiness check** Add another card, reuse shared styles, and explain the difference between its wrapper and its descendants.

1. When is a div an appropriate choice?
2. How does a descendant selector differ from a direct child selector?

## 10 — Breaking cards into nested layouts


[Course index](../README.md) · [Topics and examples](#10-topics-and-examples) · **[Student worksheet](#10-student-worksheet)**


**Prerequisites** Understand card wrappers, semantic grouping and inline-block.

**Prepare** Have the original card open and ready to sketch its boundaries. Keep the locally generated river image in the shared asset folder.

**Predict** As the card gets narrower, which part wraps and which piece keeps its 44px width?

### 10 Topics and examples

- [Sketch one direction at a time](#10-sketch-one-direction-at-a-time)
- [Build and diagnose the rows](#10-build-and-diagnose-the-rows)
- [Plan the inside of a resource preview](#10-plan-the-inside-of-a-resource-preview)
- [Recap and interview practice](#10-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[02:46:55](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=10015s)–[03:16:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=11818s) · Source lesson 10.

</details>


### 10 Sketch one direction at a time

Start with the major vertical areas. A preview has a wide image above the information region. The information region then has two adjacent pieces, a small avatar and a text column. Inside the text column there is another vertical stack of title, author and reading time. Decide which parent owns each choice before adding markup.

```text
Preview card
  Cover art
  Information row
    Avatar
    Text column
      Heading
      Author
      Reading time
```

The first nesting decision makes a gap or border across the card easy. The second separates a fixed-size image from flexible text. Give names to the real roles. Each wrapper should make a specific relationship visible in the HTML or provide a sizing or styling boundary.

### 10 Build and diagnose the rows

The demo uses inline-block for the two halves because it reuses the previous display lesson. The cover is block-level and constrained to the width of the card. The avatar has fixed dimensions and a square crop. The metadata wrapper sets its width using `calc(100% - 56px)`. This leaves room for the 44px avatar plus whitespace and clearance. Both inline boxes align to the top. Inside the metadata, heading and paragraphs stack naturally.

Hard-coded subtraction can become fragile when you change the avatar width or gaps. Toggle white space and observe what happens before switching to a modern layout. The grid lesson will replace this width budget with explicit tracks. Flexbox can arrange this row by giving one child a fixed basis and distributing remaining space to the other. Both approaches express the intent directly. They still need the same decomposition into outer and inner relationships.

### 10 Plan the inside of a resource preview

**Run** Open the preview and compare its information row at a wide viewport and a narrow viewport.


**index.html** [Open canonical source](../examples/10-nested-layouts/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Plan the inside of a resource preview</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main>
    <article class="preview">
      <img class="cover" src="../assets/river-bend.png" width="320" height="180"
           alt="A winding river beside pine trees">
      <div class="details">
        <img class="avatar" src="../assets/river-bend.png" width="44" height="44" alt="">
        <div class="metadata">
          <h1>How to record a river reading</h1>
          <p>Field station team</p>
          <p>Six minutes</p>
        </div>
      </div>
    </article>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/10-nested-layouts/styles.css)

```css
body { margin: 1rem; font-family: system-ui, sans-serif; }
.preview {
  max-width: 360px;
  border: 1px solid #719281;
  border-radius: 12px;
  overflow: hidden;
}
.cover { display: block; width: 100%; height: auto; }
.details { padding: 10px; }
.avatar, .metadata { display: inline-block; vertical-align: top; }
.avatar { width: 44px; height: 44px; border-radius: 50%; object-fit: cover; }
.metadata { width: calc(100% - 56px); }
.metadata h1 { margin: 0 0 6px; font-size: 1.1rem; }
.metadata p { margin: 0 0 3px; color: #415b51; }
```


The details wrapper owns side-by-side arrangement. `.metadata` owns vertical text flow, and the outer wrapper clips the square corners of the cover image.

**Expected** The cover stays above the metadata row. The narrow text region wraps title words without shrinking the avatar.

**Demonstrate** Delete just the metadata wrapper temporarily. Trace which headings and paragraphs drop out of the side-by-side row.

**Inspect** Highlight `.details` and `.metadata` separately. Apply temporary borders in different colors to reveal the groups.

**Try it independently** Sketch a version that adds a third stack for a date. Decide what belongs to the row and what belongs inside a stack.


### 10 Student worksheet

**[Open the student worksheet](../exercises/10-nested-layouts-practice.md)**


### 10 Recap and interview practice

Plan the page as nested regions before choosing layout properties. Each wrapper solves a local problem and leaves inner content free to follow its own flow.

**Readiness check** Sketch the boxes for an unfamiliar card and label each parent that owns a flow direction.

1. Why can setting display on an outer wrapper fail to affect inner layout?
2. What makes a calculated remaining width brittle in inline-block layouts?

## 11 — Grid tracks and card collections


[Course index](../README.md) · [Topics and examples](#11-topics-and-examples) · **[Student worksheet](#11-student-worksheet)**


**Prerequisites** Identify parent and child boxes and calculate padding and gaps.

**Prepare** Open the grid overlay in DevTools. Keep this chapter’s four cards at a wide viewport before shrinking it.

**Predict** If two grid columns are `1fr 2fr`, does the second column take two-thirds of the entire container or two-thirds of the space left after gaps?

### 11 Topics and examples

- [Declare tracks on the parent](#11-declare-tracks-on-the-parent)
- [Track minimums and nested grids](#11-track-minimums-and-nested-grids)
- [A grid of field resources](#11-a-grid-of-field-resources)
- [Recap and interview practice](#11-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[03:16:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=11818s)–[03:43:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=13438s) · Source lesson 11.

</details>


### 11 Declare tracks on the parent

Grid lays direct children into tracks. A column track is the area between two vertical grid lines, and a row track lies between two horizontal lines. `display: grid` makes the children grid items. `grid-template-columns: 100px 1fr` sets a fixed first column and a flexible second one. Without explicit placement, the browser fills cells in document order, row by row by default, and creates implicit rows for items that do not fit into the explicit grid.

In this demo `grid-template-columns: 1fr 2fr` distributes available space in the ratio 1 to 2. Calculate after gaps and fixed tracks. If the content area is 600px and gap is 12px, the remaining 588px divides into 196px and 392px, assuming content minimums are not binding. Percentages and fractions differ here. Two 50% tracks already use the full calculation width before the gap is added. Grid has its own row and column gaps, which add space between tracks without adding an outer margin.

### 11 Track minimums and nested grids

A track can be prevented from shrinking by the minimum space its content needs. Compare `1fr` with `minmax(0, 1fr)`, which permits that track to shrink below the usual automatic minimum. That does not automatically wrap a long unbreakable string. Adjust overflow-wrap on text where appropriate. For a card grid, equal fractions make consistent columns. Repeated tracks such as `repeat(3, minmax(0, 1fr))` express that symmetry directly.

Only the cards participate in the resource grid. A nested grid inside a card could use a fixed avatar column and a flexible text column, using a different gap and track sizes. The outer grid does not automatically arrange grandchildren. Supplement for narrow screens. At 560px or less, the demo uses one column so the prose has room.

### 11 A grid of field resources

**Run** Open `index.html` at a viewport wider than 640px, then narrow below 560px.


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


The grid assigns columns on `.resources`; cards are items because they are its direct children. Two row tracks appear implicitly for four children.

**Expected** A 196px and 392px pair fills the 600px container with a 12px gap. Below the breakpoint all cards form one column.

**Demonstrate** Switch the wide rule to `50% 50%` temporarily. Use the overlay to find where the extra gap pushes past the content edge.

**Inspect** Enable the browser’s Grid overlay and compare track sizes with the calculation. Look in Computed after resizing.

**Try it independently** Change the second fraction to `1fr`. Predict each width before you verify.


### 11 Student worksheet

**[Open the student worksheet](../exercises/11-css-grid-practice.md)**


### 11 Recap and interview practice

Grid uses parent-defined tracks, assigns direct children to cells, and distributes fractional space after gaps. Implicit rows appear as needed.

**Readiness check** Given a container width and gap, predict the widths of equally sized tracks. Resize and confirm the narrow track count.

1. How do fr units differ from percentages?
2. When does grid create implicit rows?
3. Why might you choose `minmax(0, 1fr)`?

## 12 — Flexbox sizing and alignment


[Course index](../README.md) · [Topics and examples](#12-topics-and-examples) · **[Student worksheet](#12-student-worksheet)**


**Prerequisites** Understand direct children, available width and basic CSS alignment.

**Prepare** Open Flexbox inspection for the toolbar. Set the window wide enough to see the 600px maximum and then resize narrower.

**Predict** When the toolbar narrows, which of its three items absorbs the lost width? Does changing `align-items` distribute them across the row?

### 12 Topics and examples

- [Find the main axis](#12-find-the-main-axis)
- [Basis, growth and shrinkage](#12-basis-growth-and-shrinkage)
- [A flexible station toolbar](#12-a-flexible-station-toolbar)
- [Recap and interview practice](#12-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[03:43:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=13438s)–[04:15:21](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=15321s) · Source lesson 12.

</details>


### 12 Find the main axis

Flexbox distributes boxes along one main axis at a time. The default flex direction is row, with the main axis running across a left-to-right English page. The cross axis runs vertically. In a column, the main axis is vertical and cross axis horizontal. `justify-content` distributes leftover space along the main axis; `align-items` sets how items line up on the cross axis. If a growing item consumes all main-axis free space, there may be nothing left for justify-content to distribute. `gap` reserves explicit spacing between flex items.

Flex layout applies to direct children. It does not change the inside of those children unless they themselves establish a layout. The default no-wrap rule keeps items on one line. Add `flex-wrap: wrap` when items may move to another line and the interface should avoid crowding. Each flex line makes its own sizing decisions.

### 12 Basis, growth and shrinkage

An item starts from its flex basis, then the layout algorithm distributes free space or negotiates a shortage. Growth factors divide positive free space. Shrink factors together with the items' base sizes determine how they share negative space. A grow factor of zero prevents absorbing extra main-axis space. `flex: 0 0 96px` gives a 96px flex basis with no growth or shrink. `flex: 1` allows the item to take leftover room. When a flex child refuses to shrink past its contents, inspect its minimum size. `min-width: 0` can permit a row item to shrink; decide separately how content should wrap.

A row of flexible controls and a grid of equal column tracks solve different problems. Flex sizes are negotiated within a line, so a wrapped line can distribute space differently from its neighbor. Choose grid when independent rows need common column boundaries. Choose flex when content and remaining room should govern a horizontal or vertical sequence.

#### 12 Keep a flexible center readable

A header's middle section may grow yet stop at a maximum width. Once it reaches that maximum, the parent's justification can distribute any remaining room between groups. A minimum width has the opposite role. It protects contents from getting narrower, so check that the protected width will still fit on mobile. As a site grows, separate header-specific styles into a second stylesheet after shared styles. Later matching rules still participate in source order when precedence and specificity tie.

### 12 A flexible station toolbar

**Run** Open `index.html`, then resize from wide to narrow while watching the input.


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


The identity holds a fixed basis and the action retains its own content size. The label, a flex item, gives its child input the full local width. The outer alignment is vertical.

**Expected** The input changes width as space changes. Identity and button retain their widths while there is enough room. The shorter boxes are centered vertically.

**Demonstrate** Switch `align-items` to `start`, then remove `min-width: 0` and inspect the change in the search label at a narrow width.

**Inspect** Use the Flexbox overlay to trace the three direct items. Compare the width of the input to the width of its label.

**Try it independently** Replace the fixed identity basis with a larger one and observe the effect on available search width.


### 12 Student worksheet

**[Open the student worksheet](../exercises/12-flexbox-practice.md)**


### 12 Recap and interview practice

Flexbox negotiates item sizes along one axis. Read direction before choosing an alignment property and check minimum sizes when items refuse to shrink.

**Readiness check** Explain why the input gets narrower without the Export button getting narrower.

1. What changes when flex-direction switches from row to column?
2. How do basis, grow and shrink work together?
3. Can justify-content distribute space after a growing item consumes it?

## 13 — Independent axes in nested flexboxes


[Course index](../README.md) · [Topics and examples](#13-topics-and-examples) · **[Student worksheet](#13-student-worksheet)**


**Prerequisites** Describe flex main and cross axes and identify direct children in a document tree.

**Prepare** Open Elements with the top-level toolbar and a message row expanded. Be ready to highlight more than one flex container.

**Predict** If the outer message row changes alignment, will its time label move away from the heading along the inner row?

### 13 Topics and examples

- [Give each relationship its own container](#13-give-each-relationship-its-own-container)
- [Shrink the right things](#13-shrink-the-right-things)
- [A field station inbox](#13-a-field-station-inbox)
- [Recap and interview practice](#13-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[04:15:21](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=15321s)–[04:44:36](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=17076s) · Source lesson 13.

</details>


### 13 Give each relationship its own container

The station inbox has a list of rows. Each message row contains an icon and a message body, so the outer message row is a horizontal flex container. Inside the message body, a header groups the subject and timestamp and places them across a second flex row. The preview paragraph remains below that header in block flow. Moving a property from the inner header to the outer row changes which children it controls. Sketch direct children before debugging alignment.

```text
Message row  →  icon | message body
                         header  →  subject | time
                         preview text
```

Each flex container has its own axes, available space and gaps. `align-items: flex-start` on the outer row sets icon and body to the top. `justify-content: space-between` on the header aligns subject and time if surplus room remains. For a separate left and right group in a toolbar, put items that should grow or shrink together in a wrapper, then size that wrapper on its parent row.

### 13 Shrink the right things

The avatar is a fixed visible marker and should stay round. Its `flex: none` gives it no growth or shrink. The message body can grow to remaining space and has `min-width: 0`. The subject wraps as needed. The timestamp is short and stays together with `white-space: nowrap`. A long preview should not force the inbox horizontally beyond the screen. Using `overflow-wrap: anywhere` on the text is a useful supplement when an identifier has no spaces.

When nested flex becomes hard to understand, temporarily outline each wrapper. Ask what would stop working if it disappeared. Keep the wrapper that owns a distinct relationship. Review source order before applying visual reordering. Assistive reading and Tab order often follow the markup rather than the visual position.

#### 13 Apply nested flex to a header

Divide a toolbar into a left identity group, a middle search group, and a right actions group. In the middle, the input and its controls form a local flex row. Make that input's item shrinkable and keep short icon controls at a stable width. An icon-only control needs an accessible name, supplied by actual text or an appropriate label. Choose local artwork you can distribute, then check its dimensions and adjacent text in your own layout.

### 13 A field station inbox

**Run** Open the inbox and resize from a wide view to about 320 CSS pixels.


**index.html** [Open canonical source](../examples/13-nested-flexbox/index.html)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>A field station inbox</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <main class="inbox">
    <h1>Station inbox</h1>
    <article class="message">
      <span class="badge" aria-hidden="true">R</span>
      <div class="copy">
        <header class="message-head">
          <h2>River sensor is back online</h2>
          <time datetime="09:20">9:20 am</time>
        </header>
        <p>Check the latest marker reading after rain.</p>
      </div>
    </article>
    <article class="message">
      <span class="badge" aria-hidden="true">T</span>
      <div class="copy">
        <header class="message-head">
          <h2>Trail review requested</h2>
          <time datetime="08:15">8:15 am</time>
        </header>
        <p>A branch is blocking the west approach.</p>
      </div>
    </article>
  </main>
</body>
</html>
```

**styles.css** [Open canonical source](../examples/13-nested-flexbox/styles.css)

```css
body { margin: 1rem; font-family: system-ui, sans-serif; }
.inbox { max-width: 34rem; }
.message {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 12px 0;
  border-bottom: 1px solid #b7d0c3;
}
.badge {
  display: grid;
  place-items: center;
  flex: none;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  color: white;
  background: #29634e;
}
.copy { flex: 1; min-width: 0; overflow-wrap: anywhere; }
.message-head { display: flex; justify-content: space-between; gap: 8px; }
.message h2 { margin: 0; font-size: 1rem; }
.message time { color: #3d5f51; white-space: nowrap; }
.message p { margin: 4px 0 0; color: #3d5f51; }
```


`.message` owns avatar and body. `.message-head` owns heading and time. The avatar uses grid only for centering its letter.

**Expected** The time sits at the right of the row while the title and preview may wrap. The avatar keeps its round shape and width.

**Demonstrate** Move `justify-content` to the outer row temporarily. Inspect why the timestamp no longer separates from its heading in the intended way.

**Inspect** Use the Flexbox overlay on each of the two nested flexboxes. Identify which one owns time alignment.

**Try it independently** Insert a subject that wraps onto two lines and decide whether time should align with the top or center of the subject.


### 13 Student worksheet

**[Open the student worksheet](../exercises/13-nested-flexbox-practice.md)**


### 13 Recap and interview practice

Nested flexboxes manage independent relationships. Debug each container with its own children, axes, and available space.

**Readiness check** Take an inbox screenshot, sketch outer and inner containers, then describe where the shrinkable child belongs.

1. What are the direct children of each flex container in this page?
2. What does min-width zero solve in a row?
3. When should a timestamp avoid wrapping?

## 14 — Fixed positioning and stacking


[Course index](../README.md) · [Topics and examples](#14-topics-and-examples) · **[Student worksheet](#14-student-worksheet)**


**Prerequisites** Know normal flow, padding, flexbox and basic browser scrolling.

**Prepare** Open a viewport under 760px high so the article visibly scrolls. Find the bar and the top offset on main.

**Predict** What will cover the title when the main content’s top padding is removed? What happens to the bar after scrolling?

### 14 Topics and examples

- [Fix a box to the viewport](#14-fix-a-box-to-the-viewport)
- [Control overlap and anchor navigation](#14-control-overlap-and-anchor-navigation)
- [A pinned field notebook header](#14-a-pinned-field-notebook-header)
- [Recap and interview practice](#14-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[04:44:36](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=17076s)–[05:07:14](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=18434s) · Source lesson 14.

</details>


### 14 Fix a box to the viewport

A normal element occupies a place in flow. A fixed box is removed from normal flow and commonly positioned relative to the viewport. In `position: fixed; top: 0; left: 0; right: 0;`, the side insets can stretch an auto-width box across the viewport. New content in flow can start beneath it because layout did not reserve its height. Put padding or an equivalent reserved area on the content container when you need its first heading visible.

Fixed positioning suits small persistent UI, such as a header or a narrow navigation region. A fixed left rail can use top, bottom and left insets and a known width. Content needs an equivalent left offset. On a small display that eats into reading space. Before fixing a sidebar, decide how it should collapse or reflow. Sticky positioning is a separate supplement. A sticky element keeps a flow slot and sticks within its scrolling context after it reaches an inset.

### 14 Control overlap and anchor navigation

Two boxes can paint over the same position. Use `z-index` within a stacking context to set their relative paint order. A larger integer can bring a box forward in the same context. A child may remain behind an outside sibling when its parent forms a lower stacking context. Avoid trying to solve every overlap by increasing the number. Inspect which ancestors create contexts and whether content is placed where it belongs.

A fixed header can hide the target reached by an in-page link. As a useful supplement, set scroll margin on anchor targets so the browser aims a bit above them. Check the page by scrolling and by following links with both pointer and keyboard. Increase zoom, because a fixed bar sized for a short label can obscure content when the label wraps.

### 14 A pinned field notebook header

**Run** Open `index.html`. Scroll until the middle section reaches the bar, then reload and choose its Jump link.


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


`inset: 0 0 auto` means top 0, both sides 0, bottom auto. Main's top padding reserves room separately. Section scroll margin leaves the anchor heading below the pinned bar.

**Expected** The bar stays at the viewport top. The heading starts below it both on load and after the anchor jump.

**Demonstrate** Disable main's top padding on a fresh load and compare with disabling the section's scroll margin after navigating to the target.

**Inspect** Check the bar's position in the box overlay before and after scrolling. Compare its high stacking order to normal content.

**Try it independently** Add a longer label, zoom to 200%, and check whether the header still leaves enough reserved space.


### 14 Student worksheet

**[Open the student worksheet](../exercises/14-fixed-position-practice.md)**


### 14 Recap and interview practice

Fixed elements leave normal flow. Reserve content clearance, use insets deliberately and check overlays and anchor targets.

**Readiness check** Explain why a fixed bar overlaps on scroll but still needs independent initial spacing.

1. Why can a fixed header cover a heading?
2. Where do z-index values compete?
3. How does fixed differ from sticky?

## 15 — Absolute positioning and containing blocks


[Course index](../README.md) · [Topics and examples](#15-topics-and-examples) · **[Student worksheet](#15-student-worksheet)**


**Prerequisites** Understand insets, normal flow, fixed positioning and stacking order.

**Prepare** Open the demo and find `.cover` and both badges. Have an unmodified copy available after toggling positioning.

**Predict** If the cover wrapper loses its relative position, where will the time badge go?

### 15 Topics and examples

- [Choose which box owns the coordinates](#15-choose-which-box-owns-the-coordinates)
- [Keep overlays legible](#15-keep-overlays-legible)
- [Badges anchored to a cover](#15-badges-anchored-to-a-cover)
- [Recap and interview practice](#15-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[05:07:14](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=18434s)–[05:33:49](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=20029s) · Source lesson 15.

</details>


### 15 Choose which box owns the coordinates

An absolutely positioned element leaves normal flow. Its inset offsets resolve against a containing block. A common way to establish one is to set `position: relative` on the intended ancestor. Without an offset, that relative position leaves the ancestor where normal layout placed it. The child's absolute position can then be placed at a corner of that ancestor using top or bottom and left or right. Other features can establish containing blocks too, such as transforms. For this lesson, the deliberate position declaration keeps ownership visible in the code.

If you remove the positioned ancestor, the absolute child looks up the ancestor chain for another applicable containing block. It may end up in a distant corner. The right and bottom offsets here are measured inward from the containing block boundaries. Browser overlays show the resulting badges and their wrapper. Compare with a fixed badge, which commonly stays in a viewport corner during scroll.

### 15 Keep overlays legible

An absolute badge paints on top of a picture without contributing to its height. Use two independent corners for short labels. On a tiny card, two lengthy badges can collide because layout is not allocating width for them. Limit badge text, increase clearance or put important information back in normal flow. Decoration can overlay the art, but a label with essential meaning needs readable color contrast. Use ordinary text for such labels so a screen reader can reach it in document order.

Overlaps can happen because of paint order, stacking contexts and deliberate z-index values. In this demo the cover and its badges are modest enough to use natural paint order. If you later place a tooltip over a card with `overflow: hidden`, remember that a large z-index cannot escape the clipping ancestor.

#### 15 Position a count on a header action

An already fixed header can also act as a containing block for absolute children. For a small notification count, anchor to the particular control inside the header instead. Give that control or its wrapper relative position, then place the small count near its top corner. Negative top or right offsets let the count overlap the edge. Preserve room for two or more digits and convey the count in the control's accessible text or description. An ancestor that clips overflow can cut off the overlapping part.

### 15 Badges anchored to a cover

**Run** Open `index.html`, then narrow the browser while watching each badge.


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


The cover's image sets the cover height through normal flow. Both badges leave that flow. Their offsets reference the cover wrapper.

**Expected** New sits at the top left and reading time at the bottom right. The title remains below the picture.

**Demonstrate** Disable `position: relative` while watching the badge corner. Restore it, then add a second card to confirm each badge can have a separate reference box.

**Inspect** Select `.length` and compare its right edge with the cover edge, then examine its closest positioned ancestor.

**Try it independently** Move the reading-time badge to top right. Reduce the viewport and check how much room is left for both labels.


### 15 Student worksheet

**[Open the student worksheet](../exercises/15-absolute-position-practice.md)**


### 15 Recap and interview practice

Use a positioned ancestor as the coordinate system for absolute children. Keep enough flow content to size the wrapper and check overlays at narrow widths.

**Readiness check** Show and explain the difference between a viewport-pinned control and a card-corner badge.

1. Why is relative positioning useful with no relative offsets?
2. Which content sizes a wrapper if its overlays are absolute?
3. Why can a tooltip be cut off even at a high z-index?

## 16 — Finish a resource catalog


[Course index](../README.md) · [Topics and examples](#16-topics-and-examples) · **[Student worksheet](#16-student-worksheet)**


**Prerequisites** Use grid for a gallery, flexbox for controls, and positioned wrappers for overlays.

**Prepare** Open the catalog with the shared local art and make the page wide enough for three cards, then enable a narrow responsive view. Locate the search label, jump links and tooltip before teaching.

**Predict** When the sidebar moves above the grid at a narrow width, which selectors keep the card time badges in the same local corners?

### 16 Topics and examples

- [Integrate from the outside inward](#16-integrate-from-the-outside-inward)
- [Make a preview component](#16-make-a-preview-component)
- [Make the tooltip available on focus](#16-make-the-tooltip-available-on-focus)
- [Field Notes catalog](#16-field-notes-catalog)
- [Recap and interview practice](#16-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[05:33:49](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=20029s)–[06:07:46](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=22066s) · Source lesson 16.

</details>


### 16 Integrate from the outside inward

Start with landmarks and readable source order. The header introduces the catalog and offers search-field access. The category navigation reaches sections by local links. Main contains a gallery of resource articles. Read the document before adding styles. Decide which groups require a flex row and which need a grid. A navigation region can use text labels with simple supporting icons. Decorative icon content should avoid duplicating those labels in the accessibility tree.

Build the shell before styling the cards. At wide widths the outer grid establishes a column for navigation and another for content. The inner grid aligns cards in independent tracks. A small flex toolbar balances the title with a search action, while each card uses regular block flow for its heading and summary. Keeping each relationship local makes resizing easier to reason about. This is an original layout project using the source lesson’s techniques for a sidebar, a header, hover tooltips and consistent previews.

### 16 Make a preview component

Each preview has an image region plus a text region. The image wrapper is positioned so the duration badge is anchored to its own corner. The cover uses a fixed aspect ratio and object-fit. This keeps tracks aligned even if a later photo arrives in a portrait shape. Body text uses a readable line length and inner spacing. The cards in this exercise are reading previews; their headings and summaries contain enough information to identify each resource without relying on a picture.

Responsive supplements. On smaller screens reduce wide card tracking from three columns to two and then to one. Switch the outer layout to one column first, so the navigation sits above the cards. Check whether text still fits at a width of 360 CSS pixels. Move each breakpoint based on available space for the actual content.

### 16 Make the tooltip available on focus

The demo’s Help link leads to the guide area. Its label names the destination even when the tooltip is hidden. The tooltip is placed inside a relatively positioned wrapper and absolutely placed below the link. Show it on wrapper hover or focus-within. Transform can offset a centered tooltip by half its own width; for a control on the right edge, aligning the tooltip to that edge avoids clipping. At narrow widths the masthead supplies the containing block instead, so the tooltip opens below the entire header and clears the search input.

Supplement for accessibility. The tooltip text is optional clarification and is associated with the Help link using aria-describedby. Reach the link with Tab and follow it with Enter. Important guidance also appears in the guide, where readers reach it without relying on hover. Touch and keyboard use need independent checks. A rich interactive popup would need additional keyboard and dismissal behavior beyond this CSS lesson.

### 16 Field Notes catalog

**Run** Open `index.html`; compare the 1024px, 700px and 360px views. Tab into Help, then follow it.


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


Outer and inner grids set independent tracks. The sidebar switches its flex direction at 800px. `.cover` and `.help` establish separate containing blocks for durations and the wide tooltip. In the narrow layout, .masthead anchors the tooltip below the header.

**Expected** Three, two, then one card per row. The Help text appears on hover and keyboard focus without pushing the catalog below it. Both navigation links go to local sections.

**Demonstrate** Keep Help focused while switching from wide to narrow. Check tooltip position, then follow Guide and return to Resources.

**Inspect** Compare grid overlays for `.shell` and `.gallery`. Inspect a badge whose positioned reference is inside the grid item.

**Try it independently** Add another reading preview and see which rows gain a cell at each width.


### 16 Student worksheet

**[Open the student worksheet](../exercises/16-catalog-project-practice.md)**


### 16 Recap and interview practice

Separate page regions from component interiors. Verify each layout at the widths and interaction states its users will encounter.

**Readiness check** Rebuild one card from the markup and stylesheet, then explain how it moves through the outer and inner grids.

1. Why are the page grid and card grid separate containers?
2. Why does absolute positioning suit a small overlay?
3. How can you expose secondary help to more than pointer users?

## 17 — Responsive CSS, shorthand, and semantics


[Course index](../README.md) · [Topics and examples](#17-topics-and-examples) · **[Student worksheet](#17-student-worksheet)**


**Prerequisites** Use grid, write selectors, and inspect computed rules. Know the complete document shell.

**Prepare** Open the briefing at about 360px and 1024px. Locate the banner, the text color on main and the separate priority note.

**Predict** At narrow width, which tracks change? If a priority note sets its own color, will the new main color still reach that note?

### 17 Topics and examples

- [Media queries respond to conditions](#17-media-queries-respond-to-conditions)
- [Shorthand, inheritance and specificity](#17-shorthand-inheritance-and-specificity)
- [Markup and comments help readers](#17-markup-and-comments-help-readers)
- [A responsive trail briefing](#17-a-responsive-trail-briefing)
- [Recap and interview practice](#17-recap-and-interview-practice)


<details>
<summary>Source video</summary>

[06:07:46](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=22066s)–[06:30:21](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=23421s) · Source lesson 17.

[Outro](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=23421s) · 06:30:21–06:31:15.

</details>


### 17 Media queries respond to conditions

A media query wraps rules that apply when a condition such as `(min-width: 680px)` is true. It changes which rules participate in the cascade. Width refers to the layout viewport in CSS pixels. A breakpoint is a content decision. Shrink the browser until the text, cards or toolbar become crowded, then choose a width at which a different layout has enough room. Mobile-first CSS gives the narrow behavior to the base rules and adds roomier arrangements as the viewport grows.

A viewport tag makes mobile widths meaningful. Use responsive DevTools to test a few widths on either side of a breakpoint. Also check ordinary browser resizing, text zoom and real touch devices when available. Watch for horizontal scrolling, clipped content and visual order that differs from reading or focus order. A good layout lets labels wrap and reserves an honest amount of space for long content.

### 17 Shorthand, inheritance and specificity

A shorthand sets its component properties together. The four-value padding form follows clockwise order starting at top. The two-value form sets vertical then horizontal. `border: 1px solid green` groups width, style and color. Shorthands can reset omitted components to initial values. For example, a later `background: white` can clear an earlier background-image. Use a longhand when you only intend to change a specific component.

Inheritance supplies values for properties such as color and many font settings when the element needs an inherited value. Padding and margin do not inherit by default. An inherited color is separate from two rules directly competing on the element. First decide which selectors match the element, which media conditions apply and which cascade precedence they use. For normal rules of the same origin, importance and layer, compare specificity in order. IDs outrank classes, attributes and pseudo-classes, which outrank type names. A tie is decided by order. In the demo `.briefing .priority` wins over `.priority`. A directly declared class on the priority note also beats the color it could otherwise inherit from main.

### 17 Markup and comments help readers

Use header for introductory information, nav for meaningful navigation, main for the primary content, and article for self-contained resources. Keep heading levels coherent so readers can scan the content outline. Semantics communicate structure, while CSS chooses the visual style. A div remains useful for generic groups.

Write an HTML comment with `<!-- ... -->` and a CSS comment with `/* ... */`. Comment a reason when the code alone cannot explain the choice. Use documentation and small experiments to extend the course. For an unexpected rule, build a small page that isolates a single selector, property or box, then inspect the result. The source outro points toward continued learning. A concrete next step is making one earlier chapter demo more readable at narrow widths and explaining what you changed.

### 17 A responsive trail briefing

**Run** Open `index.html` at 360px, then compare 679px, 680px and 1024px.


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


The base notes grid defaults to one column. The matching media rule adds two tracks and more main padding. The final `.priority` declaration loses to the more specific selector before it.

**Expected** The layout changes from one track to two at 680px. Most text inherits green; the priority article and its text remain rust-colored.

**Demonstrate** Disable the more specific priority rule to show blue, then disable the weaker one to show inherited green. Compare the Styles and Computed panels.

**Inspect** Check 679px and 680px. Inspect the track list and padding longhands. Validate which declaration supplies the computed color at both widths.

**Try it independently** Replace the two-value padding with equivalent four-value padding. Then vary one side and verify only that side changes.


### 17 Student worksheet

**[Open the student worksheet](../exercises/17-responsive-and-cascade-practice.md)**


### 17 Recap and interview practice

Use media queries to adapt space, shorthands knowingly, and DevTools to separate matched selectors from inheritance. Mark up regions by their purpose.

**Readiness check** Explain a color and layout change with one media result, one specificity result and one inheritance result.

1. Why can the earlier of two selectors win?
2. What do two and four padding values mean?
3. Which changes when a media query switches on, the CSS cascade or the HTML?
