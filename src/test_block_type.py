import unittest

from block_type import BlockType, block_to_block_type


class TestBlockType(unittest.TestCase):
    # Headings

    def test_heading_one_hash(self):
        self.assertEqual(block_to_block_type("# Title"), BlockType.HEADING)

    def test_heading_six_hashes(self):
        self.assertEqual(block_to_block_type("###### Small title"), BlockType.HEADING)

    def test_heading_seven_hashes_is_paragraph(self):
        self.assertEqual(block_to_block_type("####### Too many"), BlockType.PARAGRAPH)

    def test_heading_without_space_is_paragraph(self):
        self.assertEqual(block_to_block_type("#Title"), BlockType.PARAGRAPH)

    # Code

    def test_code(self):
        block = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_many_lines(self):
        block = "```\nx = 1\ny = 2\nprint(x + y)\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_code_not_closed_is_paragraph(self):
        block = "```\nprint('hello')"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_code_without_newline_is_paragraph(self):
        self.assertEqual(block_to_block_type("```print('hello')```"), BlockType.PARAGRAPH)

    # Quotes

    def test_quote(self):
        block = "> This is a quote\n> by a wise person"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_without_space(self):
        block = ">no space here\n>or here"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_quote_with_bad_line_is_paragraph(self):
        block = "> This is a quote\nthis line has no >"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    # Unordered lists

    def test_unordered_list(self):
        block = "- apples\n- bread\n- milk"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

    def test_unordered_list_without_space_is_paragraph(self):
        self.assertEqual(block_to_block_type("-apples"), BlockType.PARAGRAPH)

    def test_unordered_list_with_bad_line_is_paragraph(self):
        block = "- apples\nbread"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    # Ordered lists

    def test_ordered_list(self):
        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_past_ten(self):
        block = "\n".join(f"{i}. item" for i in range(1, 12))
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_ordered_list_not_starting_at_one_is_paragraph(self):
        block = "2. first\n3. second"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_skipped_number_is_paragraph(self):
        block = "1. first\n3. second"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_ordered_list_without_space_is_paragraph(self):
        self.assertEqual(block_to_block_type("1.first"), BlockType.PARAGRAPH)

    # Paragraphs

    def test_paragraph(self):
        self.assertEqual(block_to_block_type("Just some normal text."), BlockType.PARAGRAPH)

    def test_paragraph_many_lines(self):
        block = "This is a paragraph\nwith two lines."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
