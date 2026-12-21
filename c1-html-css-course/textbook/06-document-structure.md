# 06 — HTML document structure and style files

<!-- course:classroom -->

[Course index](../README.md) · [Topics and examples](#topics-and-examples) · **[Student worksheet](#student-worksheet)**

<!-- /course:classroom -->

**Prerequisites** Understand elements, paths and CSS declarations. Recognize links in a browser.

**Prepare** Open `index.html`, `night.html` and `styles.css`. Compare document titles in separate browser tabs.

**Predict** If you remove the stylesheet link from the night page, will the day page change too? What stays visible on the night page?

## Topics and examples

- [Separate metadata and content](#separate-metadata-and-content)
- [Share styles by linking a file](#share-styles-by-linking-a-file)
- [A two-page observation log](#a-two-page-observation-log)
- [Recap and interview practice](#recap-and-interview-practice)

<!-- course:video -->

<details>
<summary>Source video</summary>

[01:52:18](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=6738s)–[02:11:08](https://www.youtube.com/watch?v=G3e-cpL7ofc&t=7868s) · Source lesson 6.

</details>

<!-- /course:video -->

## Separate metadata and content

A whole HTML document declares `<!doctype html>` to request modern standards mode. It goes before the root `html` element. The language on that root helps assistive tools select pronunciation. The `head` supplies data about the page. Set UTF-8 early so the browser interprets characters correctly. The viewport meta tag sets mobile layout width to the device width and uses an initial zoom of 1. The title appears in the tab and bookmarks. The body holds the material you read or interact with.

A browser can create missing head and body tags during parsing. Seeing both in DevTools does not prove you authored them. Keep the complete shell in the file for clarity and to have an obvious place for metadata and links. Inspect View Source when you need to compare the original file with the repaired document tree.

## Share styles by linking a file

An internal `style` block applies to the document that contains it. An external stylesheet can be shared by several pages. Put `link rel="stylesheet"` in the head. `href` is relative to the HTML file location. If a CSS rule later loads an image through `url(...)`, that path instead starts at the stylesheet location. Case differences can appear to work on a local system that ignores case and then fail elsewhere. Write filenames and paths consistently.

The browser first loads HTML, then discovers stylesheet references and applies their matching rules. If a shared style seems missing, inspect the link's resolved URL, check that the actual file ends in .css, and confirm the selectors target this page's classes. Repair the path before tweaking colors. General site preferences such as font can live in one shared stylesheet. An externally hosted font adds a separate resource request. This example uses a system font stack. For offline use of a custom font, obtain permission to distribute its files, serve a local font, and provide a fallback.

### Use a web font deliberately

A hosted font provider typically gives you a stylesheet link for particular families and weights. Add the provider's link in the head, then name the font in a CSS stack. Choose only the weights you plan to use and verify the actual font in DevTools. A downloaded stylesheet can still fail to load the font files it references. The same principle applies to a Live Server editor extension or the optional local server. Serving the document over HTTP can make request failures easier to inspect. For these local files, saving and reloading is sufficient.

## A two-page observation log

**Run** Open `index.html`, follow the companion page link and read both tab titles.

<!-- course:listings -->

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

<!-- /course:listings -->

`rel` identifies a stylesheet and `href` locates it. Both HTML pages link to the same file. The main landmark is a supplemental semantic choice.

**Expected** Both pages display the same pale panel and font. Their visible headings and tab titles identify the different logs.

**Demonstrate** Rename the night page’s stylesheet reference temporarily. Inspect its unstyled content, correct the path, and refresh both pages.

**Inspect** Show the title and link within the parsed head. Compare source and Elements. If using the optional server, check the stylesheet request in Network.

**Try it independently** Change the shared background on the panel and verify both pages pick up the edit.

<!-- course:worksheet -->

## Student worksheet

**[Open the student worksheet](../exercises/06-document-structure-practice.md)**

<!-- /course:worksheet -->

## Recap and interview practice

A complete shell defines metadata and content locations. Share style rules through an external stylesheet whose path each page can resolve.

**Readiness check** Explain why an incorrect CSS file path leaves the HTML readable and locate the faulty link.

1. What is the difference between title and h1?
2. What information belongs in head?
3. How do relative URLs differ in HTML and CSS?
