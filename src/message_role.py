"""Values for the `message.role` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "MessageRole",
    "MESSAGE_ROLE_USER",
    "MESSAGE_ROLE_ASSISTANT",
)

MESSAGE_ROLE_USER: Final[Literal["user"]] = "user"
MESSAGE_ROLE_ASSISTANT: Final[Literal["assistant"]] = "assistant"

type MessageRole = ( MESSAGE_ROLE_USER | MESSAGE_ROLE_ASSISTANT )
