# 01 — HTML elements, buttons, and links

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Know how to create and save a plain-text file. No prior coding is needed.

**Prepare** Open the welcome page and its companion `hours.html` in editor tabs. Keep a blank practice file ready for changing the link.

**Predict** The first paragraph contains several spaces in its source. How many will you see between words? What changes when you select the opening-hours link?

## Topics and examples

- [How markup becomes a page](#how-markup-becomes-a-page)
- [Buttons and links have different jobs](#buttons-and-links-have-different-jobs)
- [A document can begin small](#a-document-can-begin-small)
- [Field station welcome](#field-station-welcome)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[00:01:02](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=62s)–[00:17:42](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=1062s) · Source lesson 1.

[Introduction](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=0s) · 00:00:00–00:01:02.

</details>

<!-- /course:video -->

## How markup becomes a page

HTML identifies what each part of a page means. When the browser reads the file, it turns markup into a document tree. A paragraph node contains text and can contain another element such as emphasis. What the Elements panel shows is this parsed tree. The browser may repair a missing or misplaced end tag, so a page that looks plausible can still have the wrong tree.

An opening tag such as `<p>` starts the element. Its closing tag `</p>` ends it. Text between them is its content. Nest in reverse order of opening, as in `<p>Bring a <strong>notebook</strong>.</p>`. Indent to make the nesting visible to a reader. In ordinary text the browser collapses runs of HTML spaces and newlines. Use a new paragraph for a new thought. The browser applies its own default styles to paragraphs, headings, links and controls.

## Buttons and links have different jobs

A link names a destination through its `href` attribute. The browser resolves a relative URL against the document location. `hours.html` means a named file beside the welcome page. An absolute URL starts with a scheme such as `https:` and gives the complete destination. Use descriptive link text so the destination makes sense out of context. `target="_blank"` asks for a new browsing context. Let the reader know when a new tab is expected.

A native `button` is an action control. It can receive keyboard focus, has a default appearance, and can be activated with Space or Enter. On this page no application action is attached to it. `type="button"` records that it is an ordinary push button, a distinction that matters when it is later placed in a form. Choose the element by its job and style it afterward.

## A document can begin small

The opening doctype selects standards mode. The short head supplies metadata and a tab title. The visible content belongs in the body. These few lines are a reusable shell. Chapter 6 explains what each line does and how to attach a separate stylesheet. For now, compare the file name, the browser tab title, and the visible main heading. Each has a different purpose.

## Field station welcome

**Run** Open `index.html` in a browser, then follow the opening-hours link and return from that page.

<!-- course:listings -->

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

<!-- /course:listings -->

The strong element emphasizes only one word. `href` supplies the destination and the text between the anchor tags supplies its visible label. The hours page has a reciprocal relative link.

**Expected** A heading, a spaced paragraph, an underlined link and a browser-styled button appear. The link loads the sibling page in the current tab.

**Demonstrate** Break `hours.html` by adding one character to the link path. Compare a real path failure with clicking the button, then restore the link.

**Inspect** Select the paragraph in Elements and find `strong` as its child. Compare source whitespace with its visible rendering.

**Try it independently** Add a second paragraph with a new observation. Decide whether any word deserves emphasis.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/01-html-basics-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

HTML marks up the document’s structure. Choose links for destinations and buttons for actions. Nest elements correctly and use attributes for information such as a path.

**Readiness check** Build two files, link one to the other and explain what the browser does when it resolves the destination.

1. How is an attribute different from an element's text content?
2. When would you use a button instead of a link?
3. Why can correct indentation still give you the wrong page structure?
