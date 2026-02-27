from typing import (
    Final,
    Optional,
    Callable,
)
from collections.abc import (
    Iterable,
)

from ._utils import (
    get_attr_or_item,
)
from .content_type import (
    ContentType,
    CONTENT_TYPE_TEXT,
    CONTENT_TYPE_IMAGE,
    CONTENT_TYPE_DOCUMENT,
    CONTENT_TYPE_THINKING,
    CONTENT_TYPE_REDACTED_THINKING,
    CONTENT_TYPE_TOOL_USE,
    CONTENT_TYPE_TOOL_RESULT,
)
from .image_to_str import image_to_str
from .document_to_str import document_to_str
from .thinking_to_str import thinking_to_str
# from .tool_use_to_str import tool_use_to_str
# from .tool_result_to_str import tool_result_to_str

from anthropic.types.content_block import ContentBlock
from anthropic.types.content_block_param import ContentBlockParam

__all__ = ( "content_to_str", )

type ContentToStrHandler = Callable[[(ContentBlock | ContentBlockParam)], str]

_content_to_str_handlers: Final[dict[ContentType, ContentToStrHandler]] = {
    CONTENT_TYPE_TEXT: (lambda content: get_attr_or_item(content, "text")),
    CONTENT_TYPE_DOCUMENT: document_to_str,
    CONTENT_TYPE_THINKING: thinking_to_str,
    CONTENT_TYPE_REDACTED_THINKING: (lambda _: thinking_to_str("<redacted/>")),
    # CONTENT_TYPE_TOOL_USE: tool_use_to_str,
    # CONTENT_TYPE_TOOL_RESULT: tool_result_to_str,
}

def content_to_str(
        content: (str | ContentBlock | ContentBlockParam),
        **kwargs
) -> str:
    if isinstance(content, str): return content
    content_type: Final[ContentType] = get_attr_or_item(content, "type")
    handler: Optional[ContentToStrHandler] = _content_to_str_handlers.get(content_type)
    return (
        handler(content, **kwargs) if handler
        else f"""<error>
<message>Unhandled content type: \"{content_type}\"</message>
<content>{content!r}</content>
</error>"""
    )
