from typing import (
    Final,
    Optional,
)

from ._utils import (
    get_attr_or_item,
)

from anthropic.types.thinking_block import ThinkingBlock
from anthropic.types.thinking_block_param import ThinkingBlockParam

__all__ = ( "thinking_to_str", )

def thinking_to_str(thinking: (str | ThinkingBlock | ThinkingBlockParam)) -> str:
    thinking_text: Final[str] = (thinking if isinstance(thinking, str) else get_attr_or_item(thinking, "thinking"))
    return f"<antml:thinking>{thinking_text}</antml:thinking>"
