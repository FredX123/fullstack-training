# Course request

Create a complete, beginner-friendly HTML + CSS course, in instructor mode, using the verified YouTube course and its official exercises as the learning and organizational sources.

## Destination and project context

This chat is named "c1-html-css-course" in the Codex project "fullstack-coop-training".
Put ALL new course materials in:
D:\development\workspace\training\c1-html-css-course

This folder is a SIBLING of:
D:\development\workspace\training\fullstack-coop-training
D:\development\workspace\training\java-course-textbook

Do not create a second c1-html-css-course folder inside fullstack-coop-training. Inspect the destination first and preserve any existing user work. Read applicable AGENTS.md instructions, including the teaching principles in D:\development\workspace\training\fullstack-coop-training\AGENTS.md as context. This is an explicit instructor request to author course exercises and answer keys, not to solve unrelated student project assignments.

Save this request as COURSE_REQUEST.md in the course folder so work is resumable. Work incrementally, save completed materials, and maintain PROGRESS.md and QA_REPORT.md.

## Required source material

Video:
https://www.youtube.com/watch?v=G3e-cpL7ofc

Official course/exercises/solutions:
https://supersimple.dev/courses/html-css-course#exercises

These are the user's supplied sources with tracking parameters removed. Verify the title, creator, duration, description, chapter timestamps, transcript/captions, official lesson/exercise identifiers, and available exercise/solution resources. Do not assume inaccessible page content was read.

Use appropriate available tools, including permitted metadata/transcript extraction and browser inspection when a page needs rendering. Follow any relevant tool/skill instructions. If dependencies are needed, install them in a course-specific environment and record reproducible requirements. Do not copy the Java course's virtual environment.

Do not bypass access restrictions. If a transcript or required exercise resource cannot be retrieved after reasonable attempts, document the exact limitation and request the missing material only when it genuinely blocks faithful coverage. Never fabricate timestamps, exercise IDs, instructor statements, screenshots, or test results.

## Existing course to inspect for useful patterns

The final Java companion is in:
D:\development\workspace\training\java-course-textbook

Read its README.md, SETUP.md, AUTHORING.md, a representative chapter such as textbook/01-your-first-java-program.md, its matching worksheet, and relevant build/navigation validators.

Use its FINAL classroom usability and navigation decisions as a reference. Create an original HTML/CSS course derived from the supplied HTML/CSS sources. Do not copy Java prose, Java chapter counts, Java programs, or obsolete templates. Do not modify the Java materials or the existing co-op curriculum.

## Language and format: non-negotiable

ALL learning materials must be ENGLISH: explanations, headings, navigation labels, preparation notes, teaching prompts, hints, exercises, solutions, indexes, setup and maintenance guides.
Deliver Markdown, runnable HTML/CSS examples and supporting assets. PDF is not requested. Do not impose a page count, fixed chapter count, or filler to match the Java book.

Write substantial, standalone explanations rather than an outline or a short list of syntax. Explain what a feature does, why it exists, when to use it, how the browser interprets it, and common misunderstandings.

## Classroom experience

The instructor and beginner student share a screen. Opening ANY chapter should immediately show the specific prerequisites and preparation for THAT chapter, a concise topic/example index, and a clear student worksheet link.

Keep general environment setup and the repeated teaching routine ONCE in SETUP.md. Do not repeat generic "Before you start: preparation", "Teaching sequence and page navigation", five-step teaching routines, or common installation boilerplate in every chapter.

Each chapter should contain:
- A descriptive title, chapter-specific prerequisites, and the exact files/assets/input needed before teaching.
- Verified video start/end times and timestamp links, unobtrusive enough not to bury the teaching content.
- A concise local index of its actual topics and examples.
- A specific question asking the student to predict behavior before running or changing code.
- Detailed original explanations, useful comparisons/diagrams, complete important HTML/CSS examples, browser run instructions, expected appearance/behavior, important-line/property explanations, common mistakes, and one small practice modification.
- A chapter-specific demonstration suggestion rather than a repeated generic routine.
- ONE clear plain-file link opening the matching student worksheet after the explanation.
- A concise recap, readiness check and relevant interview questions.

Keep complete code and explanations easy to find on the teaching page; do not make the instructor hunt across directories to understand an example. Link to canonical runnable source files as well. If build tools synchronize code listings, do so deterministically and preserve editable original prose.

Worksheets must:
- Be separate student-facing Markdown files, without worked answers.
- Open with clear task-stage navigation and a plain-file link back to the chapter.
- Let the student return to the chapter, use its local topic/example links for discussion, then resume practice.
- Group tasks into appropriate beginner, intermediate and challenge stages, with discussion/review prompts.
- Encourage independent prediction, experimentation and debugging.
- Fold hints so students try before seeing them.
- Include concrete acceptance criteria: what should be displayed, how spacing/layout should behave, or what should be observed in browser developer tools.

## IntelliJ IDEA Markdown preview compatibility

The user teaches using IntelliJ IDEA Ultimate Markdown Preview. The Java course exposed an issue: links combining ANOTHER filename and #fragment can fail in this preview while working in VS Code.

Therefore:
- Cross-file links MUST be plain relative paths, e.g. ../exercises/01-html-basics-practice.md.
- Do NOT use cross-file file.md#section links for worksheets, return links, chapter indexes, or reference navigation.
- Within the CURRENT document, use ordinary Markdown-heading links, e.g. #beginner-tasks, #intermediate-tasks, #challenge, #discussion.
- Reader navigation must not rely solely on custom HTML &lt;a id="..."&gt; anchors.
- Open the worksheet as a file, then choose its stage inside the worksheet. Do not keep several supposedly direct stage buttons that all rely on broken cross-file fragments.
- If generating a combined textbook, rebase links correctly and resolve repeated headings in that combined file.
- Validate this compatibility rule; checking that an HTML anchor string exists is insufficient.
- Verify in IntelliJ preview when practical. Never claim a successful UI click test unless performed. Record any environment limitation accurately.

The existing Java scripts markdown_navigation.py and its regression cases provide a useful small implementation reference; adapt only what is useful.

## Verified coverage, exercises and solutions

First analyze the actual video sequence and official exercise structure. Produce a full source-to-chapter mapping and complete outline, then continue through authoring and validation under this instruction. Do not stop merely after an outline or ask for routine approval of reversible authoring choices.

Create a chapter for each major logical lesson, grouping related video segments where appropriate while preserving their sequence and individual timestamp mappings. Do not assume the Java book's 28 chapters or its arbitrary task count applies here.

Inventory EVERY available official exercise, with its real identifier and verified source URL, and map it to a chapter/worksheet. Clearly distinguish:
1. Official-source exercises, identified and briefly paraphrased in original wording.
2. Original companion exercises/extensions.
3. Supplemental topics not taught in the supplied course.

Do not invent official exercise IDs, silently omit difficult exercises, or drop official exercises to force each chapter into six tasks. Classify difficulty yourself only when clearly labelled as an author choice. Where useful, add original exercises with approximately three beginner tasks, two intermediate tasks and an optional challenge, without duplicating official tasks merely to inflate counts.

Use original explanations, examples, task wording, and instructor implementations. Attribute the video/course and respect licenses/copyright. Link to official exercise resources rather than reproducing extensive proprietary prompt text, exercise sheets or solution code. Retain enough original companion task detail that students can work independently of the video. Keep source/download provenance and any access gaps explicit.

Instructor solutions are expressly authorized for this course. Put ALL answer keys, worked solution HTML/CSS, answer-specific notes and private answer indexes under:
c1-html-css-course/instructor-private/

Add the instructor-private/ Git ignore rule BEFORE creating answers. Never embed worked answers in student worksheets or student combined books, and never commit private materials. Validate solutions as well as demonstration examples. Explain why each solution meets its task requirements and common wrong approaches. Do not expose answer code accidentally while the instructor shares the student worksheet.

## Naming and organization

Use clear number-plus-topic filenames from the beginning. For example, subject to the verified outline:
textbook/01-html-basics.md
exercises/01-html-basics-practice.md
examples/01-html-basics/index.html
examples/01-html-basics/styles.css
instructor-private/solutions/01-html-basics-solutions.md

Avoid generic names such as 01-chapter.md or chapter01.md. Use a single editable mapping for chapter names, filenames, example paths and worksheet paths so renames cannot silently break navigation.

Expected structure, adapted to the actual course:
- README.md: concise classroom index, with direct chapter and worksheet file links.
- SETUP.md: one-time editor/browser setup, working-directory/static-server instructions when required, shared teaching routine and viewer navigation guidance.
- AUTHORING.md: build/maintenance details, kept out of the student teaching flow.
- COURSE_REQUEST.md: saved request.
- PROGRESS.md and QA_REPORT.md.
- .gitignore and reproducible dependency records where needed.
- source/: metadata, timestamp chapters, transcript/captions, approved working outline, official exercise inventory, coverage mapping, provenance and validation reports.
- textbook/: descriptive chapter files and standalone reference material.
- exercises/: topic-named student worksheets and a small index.
- examples/: canonical complete HTML/CSS demos and original/licensed local assets.
- solutions/README.md: instructor access guidance without answers.
- instructor-private/: private answer index, explanations, runnable HTML/CSS solutions and optional private combined key.
- scripts/: appropriate analysis, deterministic Markdown assembly, link/language/coverage checks and practical example/solution verification.
- output/HTML_CSS_Complete_Textbook.md.
- output/HTML_CSS_Quick_Reference.md.

Keep the directory navigation simple and purposeful. Do not add unrelated frameworks, backend code, deployment infrastructure, React/Angular, or JavaScript unless the verified course example requires a small amount and it is explicitly explained. Core lessons are HTML and CSS.

## Technical and educational quality

Teach using small working features. Cover every verified course topic deeply enough for independent later reference. Add targeted supplements such as semantic markup, accessibility and responsive checks only where useful and clearly labelled.

For important demos:
- State the problem and relevant prerequisite.
- Provide complete HTML/CSS and a reliable browser-opening/run path.
- Explain the relevant elements, selectors, cascade/specificity, box model or layout behavior when those concepts arise in the course.
- Describe expected visual results and browser interactions.
- Include a meaningful DevTools observation and common mistake when useful.
- Suggest a small independent variation.
- Prefer original local assets or properly licensed assets, with attribution. Avoid remote asset dependence for core reproducibility.

Examples should work on Windows and macOS with a normal browser. Use the simplest adequate setup. A small local static server is acceptable when file:// behavior is unsuitable; document exactly where commands run. Keep maintenance dependencies out of early student lessons.

## Validation and completion

Before reporting completion:
- Confirm every available video segment and official exercise ID is represented or explicitly documented as inaccessible.
- Verify timestamp mappings against retrieved evidence.
- Check links, file paths, local heading targets, duplicate IDs, English-only content and the IntelliJ cross-file-fragment restriction.
- Verify all listed HTML/CSS demos and instructor solutions open with their linked CSS/assets; catch missing resources and relevant browser errors.
- Run meaningful interaction/layout checks rather than tests that merely repeat implementation details.
- Render and inspect representative examples in a real browser, including key layout lessons and narrow/wide viewports where relevant. Save useful verification evidence and actual viewport details.
- Check meaningful properties of the cascade, spacing, flex/grid, positioning and responsive behavior as appropriate to the source lessons.
- Ensure code listings match actual runnable files.
- Ensure public output contains no private answers.
- Verify repeat builds are deterministic and portable.
- Record checks actually performed, remaining limitations and unverified environments honestly.

Keep the book substantial and useful; do not claim completion for scaffolding or a few sample lessons. Progress through source analysis, outline, setup, authoring, examples, worksheets, private solutions, combined Markdown outputs, and validation. Ask the user only for an actual unresolved access/content blocker or a necessary consequential decision.

Begin now by inspecting the destination and instructions, saving COURSE_REQUEST.md, retrieving the course/exercise evidence, and recording a complete working outline. Then continue building the full course. Finish by linking the English course index, first chapter, first worksheet, quick reference, instructor access instructions and QA report, with truthful validation results.
