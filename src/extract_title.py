def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            new_line = line[2:].strip()
            return new_line

    raise Exception("Invalid header")