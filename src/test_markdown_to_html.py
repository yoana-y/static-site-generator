import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToHTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = """
# Big title

### Small title with **bold**

###### Smallest title
"""

        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Big title</h1><h3>Small title with <b>bold</b></h3><h6>Smallest title</h6></div>",
        )

    def test_heading_keeps_hash_in_text(self):
        md = "# I love C#"

        node = markdown_to_html_node(md)
        self.assertEqual(node.to_html(), "<div><h1>I love C#</h1></div>")

    def test_quote(self):
        md = """
> Be kind
>to _everyone_
"""

        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>Be kind to <i>everyone</i></blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- apples
- **fresh** bread
- a [link](https://boot.dev)
"""

        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><ul><li>apples</li><li><b>fresh</b> bread</li><li>a <a href="https://boot.dev">link</a></li></ul></div>',
        )

    def test_ordered_list(self):
        md = """
1. first
2. second with `code`
3. third
"""

        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li>first</li><li>second with <code>code</code></li><li>third</li></ol></div>",
        )

    def test_ordered_list_past_ten(self):
        md = "\n".join(f"{i}. item {i}" for i in range(1, 12))

        node = markdown_to_html_node(md)
        items = "".join(f"<li>item {i}</li>" for i in range(1, 12))
        self.assertEqual(node.to_html(), f"<div><ol>{items}</ol></div>")

    def test_image_in_paragraph(self):
        md = "Look: ![a cat](https://example.com/cat.png)"

        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            '<div><p>Look: <img src="https://example.com/cat.png" alt="a cat"></img></p></div>',
        )

    def test_full_document(self):
        md = """
# My page

Some **bold** intro text.

> A wise quote

- one
- two

1. first
2. second

```
code with **stars**
```
"""

        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div>"
            "<h1>My page</h1>"
            "<p>Some <b>bold</b> intro text.</p>"
            "<blockquote>A wise quote</blockquote>"
            "<ul><li>one</li><li>two</li></ul>"
            "<ol><li>first</li><li>second</li></ol>"
            "<pre><code>code with **stars**\n</code></pre>"
            "</div>",
        )


if __name__ == "__main__":
    unittest.main()
