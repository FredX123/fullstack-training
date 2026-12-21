"""Shared topic-based paths used by the course build and validators."""


def chapter_stem(chapter):
    return f"{chapter['number']:02}-{chapter['slug']}"


def chapter_file(chapter):
    return f"textbook/{chapter_stem(chapter)}.md"


def exercise_file(chapter):
    return f"exercises/{chapter_stem(chapter)}-practice.md"


def solutions_file(chapter):
    return f"instructor-private/solutions/{chapter_stem(chapter)}-solutions.md"
