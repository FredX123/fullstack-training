# 13 — Independent axes in nested flexboxes

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Describe flex main and cross axes and identify direct children in a document tree.

**Prepare** Open Elements with the top-level toolbar and a message row expanded. Be ready to highlight more than one flex container.

**Predict** If the outer message row changes alignment, will its time label move away from the heading along the inner row?

## Topics and examples

- [Give each relationship its own container](#give-each-relationship-its-own-container)
- [Shrink the right things](#shrink-the-right-things)
- [A field station inbox](#a-field-station-inbox)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[04:15:21](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=15321s)–[04:44:36](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=17076s) · Source lesson 13.

</details>

<!-- /course:video -->

## Give each relationship its own container

The station inbox has a list of rows. Each message row contains an icon and a message body, so the outer message row is a horizontal flex container. Inside the message body, a header groups the subject and timestamp and places them across a second flex row. The preview paragraph remains below that header in block flow. Moving a property from the inner header to the outer row changes which children it controls. Sketch direct children before debugging alignment.

```text
Message row  →  icon | message body
                         header  →  subject | time
                         preview text
```

Each flex container has its own axes, available space and gaps. `align-items: flex-start` on the outer row sets icon and body to the top. `justify-content: space-between` on the header aligns subject and time if surplus room remains. For a separate left and right group in a toolbar, put items that should grow or shrink together in a wrapper, then size that wrapper on its parent row.

## Shrink the right things

The avatar is a fixed visible marker and should stay round. Its `flex: none` gives it no growth or shrink. The message body can grow to remaining space and has `min-width: 0`. The subject wraps as needed. The timestamp is short and stays together with `white-space: nowrap`. A long preview should not force the inbox horizontally beyond the screen. Using `overflow-wrap: anywhere` on the text is a useful supplement when an identifier has no spaces.

When nested flex becomes hard to understand, temporarily outline each wrapper. Ask what would stop working if it disappeared. Keep the wrapper that owns a distinct relationship. Review source order before applying visual reordering. Assistive reading and Tab order often follow the markup rather than the visual position.

### Apply nested flex to a header

Divide a toolbar into a left identity group, a middle search group, and a right actions group. In the middle, the input and its controls form a local flex row. Make that input's item shrinkable and keep short icon controls at a stable width. An icon-only control needs an accessible name, supplied by actual text or an appropriate label. Choose local artwork you can distribute, then check its dimensions and adjacent text in your own layout.

## A field station inbox

**Run** Open the inbox and resize from a wide view to about 320 CSS pixels.

<!-- course:listings -->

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

<!-- /course:listings -->

`.message` owns avatar and body. `.message-head` owns heading and time. The avatar uses grid only for centering its letter.

**Expected** The time sits at the right of the row while the title and preview may wrap. The avatar keeps its round shape and width.

**Demonstrate** Move `justify-content` to the outer row temporarily. Inspect why the timestamp no longer separates from its heading in the intended way.

**Inspect** Use the Flexbox overlay on each of the two nested flexboxes. Identify which one owns time alignment.

**Try it independently** Insert a subject that wraps onto two lines and decide whether time should align with the top or center of the subject.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/13-nested-flexbox-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Nested flexboxes manage independent relationships. Debug each container with its own children, axes, and available space.

**Readiness check** Take an inbox screenshot, sketch outer and inner containers, then describe where the shrinkable child belongs.

1. What are the direct children of each flex container in this page?
2. What does min-width zero solve in a row?
3. When should a timestamp avoid wrapping?
