"""Portable navigation for IntelliJ IDEA and other Markdown previews.

Open other documents using file-only links. Navigate within the current document
using Markdown heading IDs, without depending on custom HTML anchor support.
"""
import re
from urllib.parse import unquote


def heading_index(text):
    headings, aliases, pending, counts = set(), {}, [], {}
    fenced = False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        pending.extend(re.findall(r'<a id="([^"]+)"></a>', line))
        match = re.match(r"^#{1,6} (.+)$", line)
        if not match:
            continue
        title = match[1].strip()
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        identifier = slug + (f"-{count}" if count else "")
        headings.add(identifier)
        for alias in pending:
            aliases[alias] = identifier
        pending.clear()
    return headings, aliases


def link_targets(text):
    fenced = False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            yield from re.findall(r"\]\(([^)]+)\)", line)


def preview_link_error(target, headings):
    if "://" in target or target.startswith("mailto:"):
        return None
    name, separator, fragment = unquote(target).partition("#")
    if name and separator:
        return "cross-file fragments are unreliable in IntelliJ Markdown preview"
    if fragment and fragment not in headings:
        return "local fragment must target a Markdown heading"
    return None


def portable_links(text):
    _, aliases = heading_index(text)
    result, fenced = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            def replace(match):
                target = match[1]
                if "://" in target or target.startswith("mailto:"):
                    return match[0]
                name, separator, fragment = target.partition("#")
                if name and separator:
                    return "](" + name + ")"
                if fragment in aliases:
                    return "](#" + aliases[fragment] + ")"
                return match[0]
            line = re.sub(r"\]\(([^)]+)\)", replace, line)
        result.append(line)
    return "\n".join(result) + "\n"
