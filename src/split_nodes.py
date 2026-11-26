from textnode import TextNode, TextType  # noqa: I001
from extract_links import extract_markdown_links, extract_markdown_images

def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        split_nodes = []
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise ValueError("invalid markdown, formatted section not closed")
        for i in range(len(sections)):
            if sections[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(sections[i], TextType.TEXT))
            else:
                split_nodes.append(TextNode(sections[i], text_type))
        new_nodes.extend(split_nodes)
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []

    for old_node in old_nodes:
            if old_node.text_type != TextType.TEXT:
                new_list.append(old_node)
                continue
            remaining_text = old_node.text
            images:list = extract_markdown_images(remaining_text)


            if len(images) == 0:
                new_list.append(old_node)
                continue

            for image in images:
                sides:list = remaining_text.split(f"![{image[0]}]({image[1]})", maxsplit=1)
                left:str = sides[0]
                right:str = sides[1]

                if left != "":
                    text_to_add = TextNode(left, TextType.TEXT)
                    new_list.append(text_to_add)
                image_to_add = TextNode(image[0], TextType.IMAGE, image[1])
                new_list.append(image_to_add)
                remaining_text = right
            if remaining_text != "":
                added_text = TextNode(remaining_text, TextType.TEXT)
                new_list.append(added_text)
    return new_list



def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []

    for old_node in old_nodes:
            if old_node.text_type != TextType.TEXT:
                new_list.append(old_node)
                continue
            remaining_text = old_node.text
            links:list = extract_markdown_links(remaining_text)


            if len(links) == 0:
                new_list.append(old_node)
                continue

            for link in links:
                sides:list = remaining_text.split(f"[{link[0]}]({link[1]})", maxsplit=1)
                left:str = sides[0]
                right:str = sides[1]

                if left != "":
                    text_to_add = TextNode(left, TextType.TEXT)
                    new_list.append(text_to_add)
                link_to_add = TextNode(link[0], TextType.LINK, link[1])
                new_list.append(link_to_add)
                remaining_text = right
            if remaining_text != "":
                added_text = TextNode(remaining_text, TextType.TEXT)
                new_list.append(added_text)
    return new_list


def text_to_textnodes(text: str) -> list[TextNode]:
    converted = [TextNode(text, TextType.TEXT)]

    images:list = split_nodes_image(converted)
    links = split_nodes_link(images)
    bold = split_nodes_delimiter(links, "**", TextType.BOLD)
    italic = split_nodes_delimiter(bold, "_", TextType.ITALIC)
    last_edit = split_nodes_delimiter(italic, "`", TextType.CODE)

    return last_edit
