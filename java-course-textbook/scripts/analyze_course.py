"""Validate source alignment and regenerate the approved Markdown outline."""
import json
import re
from pathlib import Path

from course_paths import chapter_file, exercise_file

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def timestamp(seconds):
    seconds = int(seconds)
    return f"{seconds // 3600:02}:{seconds % 3600 // 60:02}:{seconds % 60:02}"


def clean_title(title):
    return re.sub(r"^\d+\.", "", title).strip()


def main():
    metadata = read("source/course_metadata.json")
    video = read("source/chapters.json")
    transcript = read("source/transcript/en.json")
    plan = read("source/textbook_outline.json")
    segments = transcript["segments"]
    errors = []
    mapping = {}
    for chapter in plan["chapters"]:
        for number in chapter["video_segments"]:
            if number in mapping:
                errors.append(f"Video segment {number} is mapped twice")
            mapping[number] = chapter["number"]
    if sorted(mapping) != list(range(1, len(video) + 1)):
        errors.append("Video segment coverage is incomplete or contains invalid IDs")
    if [c["number"] for c in plan["chapters"]] != list(range(1, len(plan["chapters"]) + 1)):
        errors.append("Textbook chapter numbers are not consecutive")
    description_times = re.findall(r"^#(\d+)\s+(\d\d:\d\d:\d\d)", metadata["description"], re.M)
    if len(description_times) != len(video):
        errors.append("Description chapter count differs from extracted chapter count")
    coverage = []
    for i, chapter in enumerate(video):
        start, end = chapter["start_time"], chapter["end_time"]
        if end <= start or (i and start != video[i - 1]["end_time"]):
            errors.append(f"Invalid or noncontiguous chapter bounds: {i+1}")
        if i < len(description_times):
            number, described_time = description_times[i]
            if int(number) != i + 1 or described_time != timestamp(start):
                errors.append(f"Chapter {i+1} differs from its description timestamp")
        captions = [s for s in segments if start <= s["start"] < end]
        if not captions:
            errors.append(f"No caption starts in video segment {i+1}")
        coverage.append({
            "video_segment": i + 1, "title": chapter["title"],
            "start_seconds": start, "end_seconds": end,
            "textbook_chapter": mapping.get(i + 1),
            "caption_segments": len(captions),
            "caption_words": sum(len(s["text"].split()) for s in captions),
            "timestamp_url": f"{metadata['webpage_url']}&t={int(start)}s",
        })
    if video[0]["start_time"] != 0 or video[-1]["end_time"] != metadata["duration"]:
        errors.append("Chapter bounds do not span the published duration")
    if any(b["start"] < a["start"] for a, b in zip(segments, segments[1:])):
        errors.append("Caption timestamps are not ordered")
    projects = re.findall(r"^#(\d+)\s+\d\d:\d\d:\d\d\s+⭐\s+(.+)$", metadata["description"], re.M)
    report = {
        "status": "passed" if not errors else "failed", "errors": errors,
        "video_chapters": len(video), "mapped_video_chapters": len(mapping),
        "textbook_chapters_proposed": len(plan["chapters"]),
        "caption_segment_count": len(segments),
        "caption_word_count": sum(len(s["text"].split()) for s in segments),
        "caption_first_start": segments[0]["start"],
        "caption_final_end": segments[-1]["start"] + segments[-1]["duration"],
        "published_duration_seconds": metadata["duration"],
        "project_demonstrations": [{"video_segment": int(n), "title": title} for n, title in projects],
        "coverage": coverage,
        "limitations": [
            "Auto-generated captions may mistranscribe technical terms and code.",
            "Chapter ends use the next published chapter start; they are not sentence boundaries.",
            "All segments have captions; this does not prove every spoken word or visual action is captured.",
            "Video pixels, on-screen code, and every transcript sentence have not been manually audited.",
            "Source coverage is not a substitute for example and Markdown checks; see their separate reports.",
        ],
    }
    (ROOT / "source/coverage_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Approved Java textbook outline", "", "Approved November 14, 2026. The user's later instruction changes the deliverables from PDF to **Markdown**.", "", "All 71 course segments remain mapped, with Java 21 as the example baseline. Page estimates no longer apply.", "", "See [the complete book](output/Java_Course_Complete_Textbook.md), [quick reference](output/Java_Quick_Reference.md), and [format decision](source/FORMAT_DECISION.md).", ""]
    for chapter in plan["chapters"]:
        n = chapter["number"]
        ids = chapter["video_segments"]
        first, last = video[ids[0] - 1], video[ids[-1] - 1]
        lines += [f"## {n:02}. {chapter['title']}", "", f"Video: {timestamp(first['start_time'])}–{timestamp(last['end_time'])}. Prerequisites: {chapter['prerequisites']}. Study: approximately {chapter['study_minutes']} minutes, excluding exercises.", "", f"[Preparation and teaching entry]({chapter_file(chapter)}#prepare-{n:02}) · [Student practice]({exercise_file(chapter)}#work-{n:02})", ""]
        lines += ["- " + section + "." for section in chapter["sections"]]
        lines += ["", "Original examples: " + "; ".join(chapter["original_examples"]) + ".", "", "Visuals: " + "; ".join(chapter["diagrams"]) + ".", ""]
    lines += ["## Source mapping", "", "The complete 71-row clickable navigation table is near the beginning of the assembled textbook. Machine-readable mapping and caption coverage remain in source/coverage_report.json.", "", "## Editable structure", "", "```text", "source/             metadata, captions, approved plan, coverage and validation reports", "textbook/           preface, 28 chapters, standalone reference and quick reference", "examples/           Java 21 sources and expected-output manifest", "exercises/          28 worksheets, six exercises each", "solutions/          instructor access instructions without answers", "instructor-private/ ignored solutions, runnable checks and combined private key", "scripts/            extraction, analysis, fixtures, Java checks and Markdown build/checks", "output/             complete textbook and quick reference Markdown", "```", ""]
    (ROOT / "OUTLINE.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("coverage", "project_demonstrations", "limitations")}, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
