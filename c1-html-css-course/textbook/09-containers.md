# 09 — Grouping content with div

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Recognize block layout and shared class rules.

**Prepare** Open both cards in Elements and collapse each wrapper to expose the sibling structure.

**Predict** If a border moves from `.card` to `.card p`, how many boxes get borders and which text leaves the original frame?

## Topics and examples

- [Group pieces that belong together](#group-pieces-that-belong-together)
- [Compose a reusable card](#compose-a-reusable-card)
- [Group reusable observation cards](#group-reusable-observation-cards)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[02:34:58](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=9298s)–[02:46:55](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=10015s) · Source lesson 9.

</details>

<!-- /course:video -->

## Group pieces that belong together

A div is a generic grouping element. It normally generates a block box and can wrap several related children. A single border or background on the wrapper surrounds the group. Without the wrapper, styling the separate heading and paragraph produces separate boxes. Parent and child relationships also determine how layout progresses. A padding declaration on a wrapper creates breathing space around the group without applying padding to each child.

A div is useful when you need a styling hook without a special document role. Later, when the group represents a complete observation that could stand on its own, an article can communicate that extra meaning. Changing the tag while retaining its class can preserve the visual layout. Select the markup by what the content represents.

## Compose a reusable card

Define one class for shared card qualities and place it on every wrapper. Put special states such as priority on a second class. A descendant selector such as `.card p` scopes paragraph styles inside card wrappers. This can match paragraphs at any nested depth. The child combinator `.card > p` restricts matches to direct children. Use a dedicated class when individual text roles need stable styling even if more nesting is introduced.

Layout boxes are nested. In the demo, the card padding separates inner content from the card boundary. The margin below separates the two wrapper boxes. A background may paint through the padding but never through the margin. Resetting the heading's default margin inside the card makes that internal first gap easier to predict. Inspect which element owns each gap before changing several margins at once.

## Group reusable observation cards

**Run** Open `index.html` and compare the shared card shape and the priority color.

<!-- course:listings -->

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

<!-- /course:listings -->

The shared wrapper sets the background and outer boundary. The paragraph beneath both cards does not match `.card p` because it is a sibling of those wrappers.

**Expected** Each card has one frame containing heading and text. Only the second frame is amber. The update line is separate.

**Demonstrate** Move the paragraph in the second card out of the wrapper. Then restore it and duplicate just the whole wrapper.

**Inspect** Hover a wrapper in the Elements tree and identify its actual border and the outside gap.

**Try it independently** Replace one wrapper with `article`, retain its classes and compare appearance and meaning.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/09-containers-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

A wrapper turns children into a layout group. Classes make that group reusable, and scoped selectors keep related styles near their component.

**Readiness check** Add another card, reuse shared styles, and explain the difference between its wrapper and its descendants.

1. When is a div an appropriate choice?
2. How does a descendant selector differ from a direct child selector?
