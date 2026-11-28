from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"

def block_to_block_type(block: str) -> BlockType:
    if block.startswith((
        "# ", "## ", "### ", "#### ", "##### ", "###### "
    )):
        new_type = BlockType.HEADING
        return new_type

    if block.startswith("```\n") and block.endswith("```"):
        new_type = BlockType.CODE
        return new_type

    if block.startswith(">"):
        lines = block.split("\n")
        result = all(line.startswith(">") for line in lines)
        if result:
            new_type = BlockType.QUOTE
            return new_type
        else:
            new_type = BlockType.PARAGRAPH
            return new_type
        
    if block.startswith("- "):
        lines = block.split("\n")
        result = all(line.startswith("- ") for line in lines)
        if result:
            new_type = BlockType.UNORDERED_LIST
            return new_type
        else:
            new_type = BlockType.PARAGRAPH
            return new_type

    if block.startswith("1. "):
        lines = block.split("\n")

        for i, line in enumerate(lines):
            if not line.startswith(f"{i+1}. "):
                new_type = BlockType.PARAGRAPH
                return new_type
        new_type = BlockType.ORDERED_LIST
        return new_type
    return BlockType.PARAGRAPH
    
            
    