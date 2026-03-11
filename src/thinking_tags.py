"""Start & end tags for `thinking` blocks in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "THINKING_TAG_START",
    "THINKING_TAG_END",
)

THINKING_TAG_START: Final[Literal["<antml:thinking>"]] = "<antml:thinking>"
THINKING_TAG_END: Final[Literal["</antml:thinking>"]] = "</antml:thinking>"
