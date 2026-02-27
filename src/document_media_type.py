from typing import (
    Final,
    Literal,
)

__all__ = (
    "DocumentMediaType",
    "DOCUMENT_MEDIA_TYPE_TEXT",
    "DOCUMENT_MEDIA_TYPE_PDF",
)

DOCUMENT_MEDIA_TYPE_TEXT: Final[Literal["text/plain"]] = "text/plain"
DOCUMENT_MEDIA_TYPE_PDF: Final[Literal["application/pdf"]] = "application/pdf"

type DocumentMediaType = (
    DOCUMENT_MEDIA_TYPE_TEXT |
    DOCUMENT_MEDIA_TYPE_PDF
)
