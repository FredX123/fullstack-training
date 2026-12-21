# Instructor access

[Classroom index](../README.md)

Use the local file tree to open `instructor-private/README.md` before class. The private index links to topic-named keys with reasoning and runnable examples. Keep that folder out of shared screens and student distributions. A checkout of the public course requires a separate private copy of the keys.

The root Git ignore pattern is `/instructor-private/`. When working in a future Git repository, use `git check-ignore instructor-private/README.md` to confirm the pattern applies, and review the staged files with `git diff --cached --name-only` before publishing. The public worksheets use folded hints for classroom discussion.
