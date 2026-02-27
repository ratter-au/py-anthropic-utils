"""Values for the `document.source.type` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "DocumentSourceType",
    "DOCUMENT_SOURCE_TYPE_TEXT",
    "DOCUMENT_SOURCE_TYPE_CONTENT",
    "DOCUMENT_SOURCE_TYPE_URL",
    "DOCUMENT_SOURCE_TYPE_BASE64",
)

DOCUMENT_SOURCE_TYPE_TEXT: Final[Literal["text"]] = "text"
DOCUMENT_SOURCE_TYPE_CONTENT: Final[Literal["content"]] = "content"
DOCUMENT_SOURCE_TYPE_URL: Final[Literal["url"]] = "url"
DOCUMENT_SOURCE_TYPE_BASE64: Final[Literal["base64"]] = "base64"

type DocumentSourceType = (
    DOCUMENT_SOURCE_TYPE_TEXT |
    DOCUMENT_SOURCE_TYPE_CONTENT |
    DOCUMENT_SOURCE_TYPE_URL |
    DOCUMENT_SOURCE_TYPE_BASE64
)
