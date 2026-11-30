import unittest  # noqa: I001
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props(self):
        child = HTMLNode("p", "paragraph")
        node = HTMLNode("h1", "heading", [child], 
        {
        "href": "https://www.google.com",
        "target": "_blank",
        })

        actual = node.props_to_html()
        expected = ' href="https://www.google.com" target="_blank"'

        self.assertEqual(actual, expected)

    def test_props_empty(self):
 
        node = HTMLNode("h1", "heading")
        actual = node.props_to_html()
        expected = ""

        self.assertEqual(actual, expected)

    def test_defaul_values(self):
        node = HTMLNode()

        self.assertIsNone(node.tag)
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_p_withprop(self):

        test_node = LeafNode("p", "Hello, world!", {"href": "https://www.google.com"})
        actual = test_node.to_html()
        expected = '<p href="https://www.google.com">Hello, world!</p>' 

        self.assertEqual(actual, expected)

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_many_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>",
        )

    def test_to_html_with_props(self):
        node = ParentNode("div", [LeafNode("span", "child")], {"class": "box"})
        self.assertEqual(
            node.to_html(),
            '<div class="box"><span>child</span></div>',
        )

    def test_to_html_nested_parents_with_props(self):
        link = ParentNode("a", [LeafNode("b", "click")], {"href": "https://boot.dev"})
        node = ParentNode("p", [LeafNode(None, "Go: "), link])
        self.assertEqual(
            node.to_html(),
            '<p>Go: <a href="https://boot.dev"><b>click</b></a></p>',
        )

    def test_to_html_many_parents_side_by_side(self):
        node = ParentNode(
            "ul",
            [
                ParentNode("li", [LeafNode(None, "one")]),
                ParentNode("li", [LeafNode(None, "two")]),
            ],
        )
        self.assertEqual(node.to_html(), "<ul><li>one</li><li>two</li></ul>")

    def test_to_html_no_tag_raises(self):
        node = ParentNode(None, [LeafNode("span", "child")])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_empty_tag_raises(self):
        node = ParentNode("", [LeafNode("span", "child")])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_no_children_raises(self):
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_empty_children_raises(self):
        node = ParentNode("div", [])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_error_in_child_raises(self):
        node = ParentNode("div", [LeafNode("span", None)])
        with self.assertRaises(ValueError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()