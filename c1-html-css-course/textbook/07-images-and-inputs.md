# 07 — Images and text inputs

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Use a relative path and recognize width, height, padding and borders.

**Prepare** Locate `../assets/river-bend.png` from the example folder. Have a narrow browser view and a wide one ready.

**Predict** If a wide image is placed in a square with `object-fit: cover`, which part of the image will be lost? What will clicking the input label do?

## Topics and examples

- [Images have a source and a role](#images-have-a-source-and-a-role)
- [Style a text control](#style-a-text-control)
- [Field photo and search field](#field-photo-and-search-field)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[02:11:08](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=7868s)–[02:25:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=8742s) · Source lesson 7.

</details>

<!-- /course:video -->

## Images have a source and a role

The image element is void. Use `src` to request the image and `alt` to provide a text alternative. A useful alternative explains the information the image contributes. For a purely decorative image beside equivalent text, use empty alt so assistive tools can skip it. A broken path is easier to diagnose if you compare the document's resolved image URL to the file's exact name.

With a real image width and height recorded in the HTML attributes, the browser can estimate its aspect ratio before loading it. CSS can resize the box. For an undistorted full image, constrain the width and let height be automatic. For a deliberate crop, assign both box dimensions and set `object-fit: cover`. The browser scales the image until both dimensions are covered, then clips the excess. `contain` instead shows the whole image inside the box and may leave empty space. `object-position` chooses which area to keep visible.

## Style a text control

An `input` element with type search is a native text control, also a void element. A label's `for` value points to the input's `id`, so selecting the label focuses the corresponding field. The visible label remains while the user types. A placeholder can show an example and disappears when content is entered. `::placeholder` styles that hint. Supplement for accessibility. Use distinctive focus styling and keep the label when making the control compact.

Apply padding for breathing room, border for its edge and inherited font to fit the page. In the demo, border-box ensures the border and padding fit within the declared width. The demo accepts text locally. A real search results feature would need a data source and additional behavior.

## Field photo and search field

**Run** Open `index.html` and leave the shared image in `examples/assets`. Click the label and type a trail name.

<!-- course:listings -->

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

<!-- /course:listings -->

The intrinsic image has a 320 by 180 aspect ratio. The CSS requests a 180px-tall crop; width can shrink below 180px. `for` and `id` connect label and input.

**Expected** The wide illustration is cropped into a rounded square when space permits. The input receives focus from its label and typed text replaces the hint.

**Demonstrate** Toggle `object-fit` between cover, contain and fill. Compare empty space and distorted shapes.

**Inspect** Inspect rendered and natural image dimensions. Check the label association and computed input padding.

**Try it independently** Move `object-position` horizontally to favor the right edge and identify what changes in the crop.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/07-images-and-inputs-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

Image dimensions belong to the element box, while object-fit controls the artwork inside. A visible label describes the field independently of its current value.

**Readiness check** Demonstrate a crop without stretch and verify that clicking the label focuses the input.

1. What is the difference between cover and contain?
2. When is empty alt appropriate?
3. Why should a text field have a label even with a placeholder?
