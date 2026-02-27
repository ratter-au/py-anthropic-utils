from typing import (
    Final,
    Optional,
)
from collections.abc import (
    Iterable,
)

from ._utils import (
    get_attr_or_item,
)
from .message_role import (
    MessageRole,
    MESSAGE_ROLE_USER,
    MESSAGE_ROLE_ASSISTANT,
)
from .message_role_label import (
    MESSAGE_ROLE_LABEL_USER,
    MESSAGE_ROLE_LABEL_ASSISTANT,
)
from .message_stop_reason import (
    MessageStopReason,
    MESSAGE_STOP_REASON_END_TURN,
    MESSAGE_STOP_REASON_PAUSE_TURN,
    MESSAGE_STOP_REASON_STOP_SEQUENCE,
)
from .content_to_str import content_to_str

from anthropic.types.message import Message
from anthropic.types.message_param import MessageParam
from anthropic.types.content_block import ContentBlock
from anthropic.types.content_block_param import ContentBlockParam

__all__ = ( "message_to_str", )

def message_to_str(message: Message | MessageParam) -> str:
    """Convert a message to a string."""
    role: Final[MessageRole] = get_attr_or_item(message, "role")
    stop_reason: Final[Optional[MessageStopReason]] = get_attr_or_item(message, "stop_reason")
    stop_sequence: Final[Optional[str]] = (get_attr_or_item(message, "stop_sequence") if stop_reason == MESSAGE_STOP_REASON_STOP_SEQUENCE else None)
    content: Final[Iterable[ContentBlock | ContentBlockParam]] = get_attr_or_item(message, "content")
    return (
        "\n\n".join(map(content_to_str, content))
        + (
            MESSAGE_ROLE_LABEL_ASSISTANT if role == MESSAGE_ROLE_USER else
            MESSAGE_ROLE_LABEL_USER if stop_reason == MESSAGE_STOP_REASON_END_TURN else
            "" if stop_reason == MESSAGE_STOP_REASON_PAUSE_TURN else
            stop_sequence if stop_reason == MESSAGE_STOP_REASON_STOP_SEQUENCE else
            f"<{stop_reason}/>"
        )
    )
