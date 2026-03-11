from typing import (
    Final,
)

from ._utils import (
    get_attr_or_item,
)
from .thinking_tags import (
    THINKING_TAG_START,
    THINKING_TAG_END,
)

from anthropic.types.thinking_block import ThinkingBlock
from anthropic.types.thinking_block_param import ThinkingBlockParam

__all__ = ( "thinking_to_str", )

def thinking_to_str(thinking: (str | ThinkingBlock | ThinkingBlockParam)) -> str:
    thinking_text: Final[str] = (thinking if isinstance(thinking, str) else get_attr_or_item(thinking, "thinking"))
    return (THINKING_TAG_START + thinking_text + THINKING_TAG_END)
