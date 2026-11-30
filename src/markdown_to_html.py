from markdown_blocks import markdown_to_blocks
from block_type import BlockType, block_to_block_type
from split_nodes import text_to_textnodes
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextType, TextNode, text_node_to_html_node


def text_to_children(text: str) -> list[LeafNode]:
    children:list = text_to_textnodes(text)
    result = []

    for child in children:
        result.append(text_node_to_html_node(child))
    return result


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            text = block.replace("\n", " ")
            children = text_to_children(text)
            node = ParentNode("p", children)

            block_nodes.append(node)

        if block_type == BlockType.HEADING:
            level = 0
            for char in block:
                if char == "#":
                    level += 1
                elif char == " ":
                    break
            text = block[level+1:]
            children = text_to_children(text)
            node = ParentNode(f"h{level}", children)
            block_nodes.append(node)

        if block_type == BlockType.QUOTE:
            lines = block.split("\n")
            new_lines = [line[1:].strip() for line in lines] 

            text = " ".join(new_lines)
            children = text_to_children(text)
            node = ParentNode("blockquote", children)
            block_nodes.append(node)

        if block_type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            li_nodes = []
            for line in lines:
                text = line[2:]
                children = text_to_children(text)
                li_node = ParentNode("li", children)
                li_nodes.append(li_node)
            node = ParentNode("ul", li_nodes)
            block_nodes.append(node)

        if block_type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            li_nodes = []
            for line in lines:
                parts = line.split(". ", 1)
                text = parts[1]
                children = text_to_children(text)
                li_node = ParentNode("li", children)
                li_nodes.append(li_node)
            node = ParentNode("ol", li_nodes)
            block_nodes.append(node)

        if block_type == BlockType.CODE:
            text = block[4:-3]
            text_node = TextNode(text, TextType.TEXT)
            leaf = text_node_to_html_node(text_node)
            code_node = ParentNode("code", [leaf])
            node = ParentNode("pre", [code_node])
            block_nodes.append(node)

    return ParentNode("div", block_nodes)