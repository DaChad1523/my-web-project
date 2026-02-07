import re
from enum import Enum, auto

class BlockType(Enum):
    PARAGRAPH = auto()
    HEADING = auto()
    CODE = auto()
    QUOTE = auto()
    UNORDERED_LIST = auto()
    ORDERED_LIST = auto()

def block_to_block_type(block: str) -> BlockType:
    # Code block: starts with ```\n and ends with ```
    if block.startswith("```") and block.endswith("```") and "\n" in block:
        return BlockType.CODE

    # Heading: 1–6 # followed by a space
    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    lines = block.split("\n")

    # Quote block: every line starts with >
    if all(line.startswith(">") or line.startswith("> ") for line in lines):
        return BlockType.QUOTE

    # Unordered list: every line starts with "- "
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # Ordered list: lines must be numbered 1., 2., 3., ...
    ordered = True
    for i, line in enumerate(lines, start=1):
        if not re.match(rf"^{i}\. ", line):
            ordered = False
            break
    if ordered:
        return BlockType.ORDERED_LIST

    # Default: paragraph
    return BlockType.PARAGRAPH

