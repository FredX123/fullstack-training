# 10 — Breaking cards into nested layouts

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Understand card wrappers, semantic grouping and inline-block.

**Prepare** Have the original card open and ready to sketch its boundaries. Keep the locally generated river image in the shared asset folder.

**Predict** As the card gets narrower, which part wraps and which piece keeps its 44px width?

## Topics and examples

- [Sketch one direction at a time](#sketch-one-direction-at-a-time)
- [Build and diagnose the rows](#build-and-diagnose-the-rows)
- [Plan the inside of a resource preview](#plan-the-inside-of-a-resource-preview)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[02:46:55](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=10015s)–[03:16:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=11818s) · Source lesson 10.

</details>

<!-- /course:video -->

## Sketch one direction at a time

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

## Build and diagnose the rows

The demo uses inline-block for the two halves because it reuses the previous display lesson. The cover is block-level and constrained to the width of the card. The avatar has fixed dimensions and a square crop. The metadata wrapper sets its width using `calc(100% - 56px)`. This leaves room for the 44px avatar plus whitespace and clearance. Both inline boxes align to the top. Inside the metadata, heading and paragraphs stack naturally.

Hard-coded subtraction can become fragile when you change the avatar width or gaps. Toggle white space and observe what happens before switching to a modern layout. The grid lesson will replace this width budget with explicit tracks. Flexbox can arrange this row by giving one child a fixed basis and distributing remaining space to the other. Both approaches express the intent directly. They still need the same decomposition into outer and inner relationships.

## Plan the inside of a resource preview

**Run** Open the preview and compare its information row at a wide viewport and a narrow viewport.

<!-- course:listings -->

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

<!-- /course:listings -->

The details wrapper owns side-by-side arrangement. `.metadata` owns vertical text flow, and the outer wrapper clips the square corners of the cover image.

**Expected** The cover stays above the metadata row. The narrow text region wraps title words without shrinking the avatar.

**Demonstrate** Delete just the metadata wrapper temporarily. Trace which headings and paragraphs drop out of the side-by-side row.

**Inspect** Highlight `.details` and `.metadata` separately. Apply temporary borders in different colors to reveal the groups.

**Try it independently** Sketch a version that adds a third stack for a date. Decide what belongs to the row and what belongs inside a stack.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/10-nested-layouts-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Plan the page as nested regions before choosing layout properties. Each wrapper solves a local problem and leaves inner content free to follow its own flow.

**Readiness check** Sketch the boxes for an unfamiliar card and label each parent that owns a flow direction.

1. Why can setting display on an outer wrapper fail to affect inner layout?
2. What makes a calculated remaining width brittle in inline-block layouts?
