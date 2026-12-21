# Quality assurance

[Course index](README.md) · [Progress](PROGRESS.md) · [Source evidence](source/README.md)

## Results

| Check | Observed result |
| --- | --- |
| Video and source map | YouTube's expanded description identified 17 teaching lessons, an intro and an outro. The player showed 6:31:15. All 19 ranges are represented. |
| Exercise coverage | 103 distinct lettered IDs from the complete pinned repository tree are mapped to 17 worksheets. All 103 have instructor review notes and links to publisher artifacts. |
| Original practice | 51 staged companion tasks with folded hints and acceptance checks. Each of the 17 chapter keys provides a corresponding runnable page. |
| Static verification | 86 Markdown documents and 40 local HTML pages checked. The validator checked relative paths, headings, IntelliJ file-only navigation rules, duplicate IDs, linked resources, accessible image attributes and labels, coverage, the language script guard, and source-listing parity. Two rebuilds produced identical Markdown and example snapshots. |
| Browser load | Chrome 158.0.8127.108 on Windows loaded all 40 local HTML pages, comprising 19 public examples and 21 private answer pages. Their local stylesheets and image assets loaded. The test observed zero browser or resource errors. |
| Browser behavior | 11 test groups passed, covering relative navigation, specificity, keyboard focus, hover, reduced motion, box widths, label activation, grid gaps, flex sizing, positioning, anchor clearance, catalog reflow, and inheritance. |
| Visual inspection | Grid and catalog captures inspected at 1024×800 and 360×780 CSS pixels. Catalog assertions also ran at 700×800. Device scale factor was 1. Additional test widths included 320, 400, 679, 680, 759 and 760 CSS pixels. The final narrow catalog screenshot shows the focused Help tip below the search field. |
| IntelliJ Preview | IntelliJ IDEA 2026.1.5.2 on Windows in Safe Mode. Clicked from the index to Chapter 1, used the chapter's local worksheet shortcut, opened the separate worksheet, jumped to Intermediate tasks, and clicked Return to chapter. Preview showed folded hints. |
| Private material | The private directory was ignored before any worked solutions were written. An isolated Git probe matched the root `/instructor-private/` rule for the instructor index and a runnable key. Public exports were checked for private paths and answer markers. The course root has no Git repository. |

Run the [maintenance commands](AUTHORING.md) for a fresh check. Static and browser reports, plus the grid and catalog screenshots, are saved in the ignored `.checks/` directory. [Static report](.checks/static-results.json) · [Browser report](.checks/browser-results.json) · [Wide catalog](.checks/catalog-1024x800.png) · [Narrow keyboard tooltip](.checks/catalog-360x780-keyboard-tooltip.png) · [Wide grid](.checks/grid-1024x800.png) · [Narrow grid](.checks/grid-360x780.png)

## Source and environment limits

- The live English YouTube transcript opened and its opening cues were checked. A full archived transcript and cue-by-cue verification are unavailable in this course. The timestamp evidence comes from the publisher's visible chapter links and exact player duration.
- The publisher's course directory advertises 107 exercises. The available repository tree supports 103 distinct IDs. The remaining four are unverified. Some official prompt recordings showed a disabled player at 0:00, and one lesson 10 prompt image returned AccessDenied. For the affected mapped IDs, the summaries use the publisher's solution behavior or step images where available. See the [official exercise inventory](source/EXERCISES.md).
- The official practice review links to publisher implementations. Browser results cover the local original demos and original companion answer pages. They do not certify the publisher files.
- macOS execution, other browsers, real mobile devices and a screen-reader session remain unverified. IntelliJ click testing used the first lesson path. Other Markdown paths were checked statically.
