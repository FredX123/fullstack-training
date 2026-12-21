"""Regression cases for the reported IntelliJ preview navigation failure."""
import unittest

from markdown_navigation import heading_index, link_targets, portable_links, preview_link_error


class PreviewNavigationTests(unittest.TestCase):
    def test_reported_cross_file_worksheet_links(self):
        original = "\n".join(
            f"[{label}](../exercises/01-your-first-java-program-practice.md#{anchor})"
            for label, anchor in [("Beginner", "work-01"), ("Intermediate", "intermediate-01"),
                                  ("Challenge", "challenge-01"), ("Discussion", "discussion-01")]
        )
        self.assertTrue(all(preview_link_error(t, set()) for t in link_targets(original)))
        fixed = list(link_targets(portable_links(original)))
        self.assertEqual(fixed, ["../exercises/01-your-first-java-program-practice.md"] * 4)

    def test_current_file_sections_use_real_headings(self):
        text = '[Start](#work-01)\n<a id="work-01"></a>\n## Beginner tasks\n'
        fixed = portable_links(text)
        headings, _ = heading_index(fixed)
        self.assertEqual(list(link_targets(fixed)), ["#beginner-tasks"])
        self.assertIsNone(preview_link_error("#beginner-tasks", headings))
        self.assertIsNotNone(preview_link_error("#work-01", headings))

    def test_combined_book_repeated_headings_stay_distinct(self):
        text = ('[One](#recap-01) [Two](#recap-02)\n'
                '<a id="recap-01"></a>\n## Recap\n'
                '<a id="recap-02"></a>\n## Recap\n')
        self.assertEqual(list(link_targets(portable_links(text))), ["#recap", "#recap-1"])

    def test_external_timestamp_and_code_are_preserved(self):
        text = ('[Video](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=658s#player)\n'
                '```text\n[example](file.md#section)\n```\n')
        self.assertEqual(portable_links(text), text)

    def test_normalization_is_idempotent(self):
        text = '[File](file.md#part) [Here](#part)\n<a id="part"></a>\n## A topic\n'
        once = portable_links(text)
        self.assertEqual(portable_links(once), once)


if __name__ == "__main__":
    unittest.main()
