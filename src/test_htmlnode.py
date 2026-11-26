import unittest  # noqa: I001
from htmlnode import HTMLNode, LeafNode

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

        

if __name__ == "__main__":
    unittest.main()