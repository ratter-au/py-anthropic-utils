"""Values for the `content.type` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "ContentType",
    "CONTENT_TYPE_TEXT",
    "CONTENT_TYPE_IMAGE",
    "CONTENT_TYPE_DOCUMENT",
    "CONTENT_TYPE_SEARCH_RESULT",
    "CONTENT_TYPE_THINKING",
    "CONTENT_TYPE_REDACTED_THINKING",
    "CONTENT_TYPE_TOOL_USE",
    "CONTENT_TYPE_TOOL_RESULT",
    "CONTENT_TYPE_SERVER_TOOL_USE",
    "CONTENT_TYPE_WEB_SEARCH_TOOL_RESULT",
)

CONTENT_TYPE_TEXT: Final[Literal["text"]] = "text"
CONTENT_TYPE_IMAGE: Final[Literal["image"]] = "image"
CONTENT_TYPE_DOCUMENT: Final[Literal["document"]] = "document"
CONTENT_TYPE_SEARCH_RESULT: Final[Literal["search_result"]] = "search_result"
CONTENT_TYPE_THINKING: Final[Literal["thinking"]] = "thinking"
CONTENT_TYPE_REDACTED_THINKING: Final[Literal["redacted_thinking"]] = "redacted_thinking"
CONTENT_TYPE_TOOL_USE: Final[Literal["tool_use"]] = "tool_use"
CONTENT_TYPE_TOOL_RESULT: Final[Literal["tool_result"]] = "tool_result"
CONTENT_TYPE_SERVER_TOOL_USE: Final[Literal["server_tool_use"]] = "server_tool_use"
CONTENT_TYPE_WEB_SEARCH_TOOL_RESULT: Final[Literal["web_search_tool_result"]] = "web_search_tool_result"

type ContentType = (
    CONTENT_TYPE_TEXT |
    CONTENT_TYPE_IMAGE |
    CONTENT_TYPE_DOCUMENT |
    CONTENT_TYPE_SEARCH_RESULT |
    CONTENT_TYPE_THINKING |
    CONTENT_TYPE_REDACTED_THINKING |
    CONTENT_TYPE_TOOL_USE |
    CONTENT_TYPE_TOOL_RESULT |
    CONTENT_TYPE_SERVER_TOOL_USE |
    CONTENT_TYPE_WEB_SEARCH_TOOL_RESULT
)
