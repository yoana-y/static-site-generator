from enum import Enum  # noqa: I001
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "plain"
    ITALIC = "italic"
    BOLD = "bold"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"    

class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type:TextType = text_type
        self.url= url

    def __eq__(self, other: "TextNode"):
        if (self.text == other.text  # noqa: SIM103
            and self.text_type == other.text_type 
            and self.url == other.url):  
            return True
        return False

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:  
    if text_node.text_type == TextType.TEXT:
        node = LeafNode(None, text_node.text, None)
        return node
    if text_node.text_type == TextType.BOLD:
        node = LeafNode("b", text_node.text, None)
        return node
    if text_node.text_type == TextType.ITALIC:
        node = LeafNode("i", text_node.text, None)
        return node
    if text_node.text_type == TextType.LINK:
        node = LeafNode("a", text_node.text, {"href": text_node.url})
        return node
    if text_node.text_type == TextType.CODE:
        node = LeafNode("code", text_node.text, None)
        return node
    if text_node.text_type == TextType.IMAGE:
        node = LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
        return node
    else:
        raise Exception("Invalid type")  # noqa: TRY002
