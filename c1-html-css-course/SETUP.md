# Setup and shared-screen teaching

[Course index](README.md) · [Start Chapter 1](textbook/01-html-basics.md)

## Set up once

1. Open the course folder in IntelliJ IDEA or another plain-text editor. Keep the file extensions visible in the operating system. A browser and the editor are all the student needs.
2. Open the matching chapter in Markdown Preview, its source folder in the editor, and its `index.html` in a browser. In File Explorer on Windows or Finder on macOS, double-click the HTML file or choose **Open With** and select a browser.
3. Copy a demo’s folder before experimenting. Keep the copy beside the original if it uses paths like `../assets/river-bend.png`, or carry the assets with it and update the paths. Maintain a separate practice folder for work you want to keep.
4. Save edits, then reload the browser. If a change seems absent, check the address bar for the active file and open DevTools. Right-click the page and choose **Inspect**. The Elements panel shows the parsed document and its style rules. The Network panel can help identify missing files when served over HTTP.

The supplied demos work as local files. For an optional local server, open a terminal **in the course root** and run `python -m http.server 8000 --bind 127.0.0.1 --directory examples` on Windows or `python3 -m http.server 8000 --bind 127.0.0.1 --directory examples` on macOS. With the server running, open [the first demo on localhost](http://127.0.0.1:8000/01-html-basics/). Stop the server with Ctrl+C. Use the local file path for private preparations.

## Teach from the chapter

Open the chapter and its matching worksheet in separate tabs. Read the chapter’s preparation and prediction question together. Ask the student for a reason, then run the demo and inspect one observable result. Invite the student to make a change and describe what happened. During practice, leave the student in control of the editor. Return to the chapter through the worksheet’s file link, choose a local topic, then resume the exercise.

Capture a prediction, a browser observation and a short explanation. Expand a folded worksheet hint after the student's first attempt. Discuss process during the shared session and open answer material only in a separate, private preparation session.

## Navigate in IntelliJ IDEA Preview

Between Markdown documents, select a plain-file link. Inside the new document, choose an ordinary heading link such as Beginner tasks. Keep both pages open to switch between discussion and practice. The course uses plain relative paths across files because Preview can fail on links that combine a different filename and a fragment. [JetBrains Markdown preview issue](https://youtrack.jetbrains.com/issue/IJPL-258256)
