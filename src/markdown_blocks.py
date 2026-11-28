

def markdown_to_blocks(markdown: str) -> list[str]:

    markdown_blocks:list[str] = markdown.split(sep="\n\n")
    blocks = []

    for block in markdown_blocks:
        block = block.strip()

        if block != "":
            blocks.append(block)

    return blocks