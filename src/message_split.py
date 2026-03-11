from typing import (
    Final,
    Optional,
)

from anthropic.types.message_param import MessageParam
from anthropic.types.text_block_param import TextBlockParam

from .message_role import (
    MessageRole,
    MESSAGE_ROLE_USER,
    MESSAGE_ROLE_ASSISTANT,
)
from .message_role_label import (
    MESSAGE_ROLE_LABEL_USER,
    MESSAGE_ROLE_LABEL_ASSISTANT,
)
from .content_type import (
    CONTENT_TYPE_TEXT,
)

__all__ = ( "message_split", )

def message_split(text: str, initial_role: Optional[MessageRole] = None) -> tuple[str, MessageParam]:
    """Split text into a prefix followed by strictly alternating ‘Human’ & ‘Assistant’ messages.

    TODO:
    - Parse different types of content blocks blocks, not just text.
    - Accept an iterable as input and produce output as an iterator (via `yield`).

    """
    messages: Final[list[MessageParam]] = []
    initial_text: str = ""
    remaining_text: str = text
    next_label: str = ""
    current_message_text: str = ""
    current_message_is_empty: bool = False
    turn_index: int = 0

    current_role: str = ("system" if not initial_role else initial_role)
    next_label_sought: str = (MESSAGE_ROLE_LABEL_ASSISTANT if initial_role == MESSAGE_ROLE_USER else MESSAGE_ROLE_LABEL_USER)

    [initial_text, next_label, remaining_text] = remaining_text.partition(next_label_sought)
    while next_label:
        if current_message_is_empty: raise ValueError(f"Empty message at turn {turn_index} is not the last message in the conversation")
        turn_index += 1
        current_role = (MESSAGE_ROLE_ASSISTANT if current_role == MESSAGE_ROLE_USER else MESSAGE_ROLE_USER)
        next_label_sought = (MESSAGE_ROLE_LABEL_ASSISTANT if current_role == MESSAGE_ROLE_USER else MESSAGE_ROLE_LABEL_USER)
        [current_message_text, next_label, remaining_text] = remaining_text.partition(next_label_sought)
        current_message_text = current_message_text.rstrip()
        current_message_is_empty = not current_message_text
        messages.append(MessageParam(
            role=current_role,
            content=[
                TextBlockParam(
                    type=CONTENT_TYPE_TEXT,
                    text=current_message_text,
                ),
            ],
        ))
    return (initial_text, messages)
