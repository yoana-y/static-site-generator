import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#    Hello   "), "Hello")

    def test_title_not_on_first_line(self):
        md = """
Welcome to my site!

# Tolkien Fan Club

Some text.
"""
        self.assertEqual(extract_title(md), "Tolkien Fan Club")

    def test_skips_smaller_headings(self):
        md = """
## Blog posts

### Older posts

# The Real Title
"""
        self.assertEqual(extract_title(md), "The Real Title")

    def test_two_titles_returns_first(self):
        md = """
# First Title

# Second Title
"""
        self.assertEqual(extract_title(md), "First Title")

    def test_keeps_inline_markdown(self):
        self.assertEqual(extract_title("# My **bold** title"), "My **bold** title")

    def test_no_title_raises(self):
        md = """
Just a paragraph.

- and a list
"""
        with self.assertRaises(Exception):
            extract_title(md)

    def test_only_smaller_headings_raises(self):
        md = """
## Not a title

### Also not a title
"""
        with self.assertRaises(Exception):
            extract_title(md)

    def test_hash_without_space_raises(self):
        with self.assertRaises(Exception):
            extract_title("#NoSpace")

    def test_empty_string_raises(self):
        with self.assertRaises(Exception):
            extract_title("")


if __name__ == "__main__":
    unittest.main()
