import re


def extract_markdown_images(text: str) -> list[tuple]:

    text_and_url = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return text_and_url

def extract_markdown_links(text) -> list[tuple]:

    text_and_url = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return text_and_url
