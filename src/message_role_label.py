"""Message role labels as seen by the language model."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "MESSAGE_ROLE_LABEL_USER",
    "MESSAGE_ROLE_LABEL_ASSISTANT",
)

MESSAGE_ROLE_LABEL_USER: Final[Literal["\n\nHuman: "]] = "\n\nHuman: "
MESSAGE_ROLE_LABEL_ASSISTANT: Final[Literal["\n\nAssistant: "]] = "\n\nAssistant: "
