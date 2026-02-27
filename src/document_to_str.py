from typing import (
    Final,
    Optional,
)

from ._utils import (
    get_attr_or_item,
)
from .document_source_type import (
    DocumentSourceType,
    DOCUMENT_SOURCE_TYPE_TEXT,
    DOCUMENT_SOURCE_TYPE_CONTENT,
    DOCUMENT_SOURCE_TYPE_URL,
    DOCUMENT_SOURCE_TYPE_BASE64,
)
from .content_type import (
    ContentType,
    CONTENT_TYPE_TEXT,
    CONTENT_TYPE_IMAGE,
)
from .document_media_type import DocumentMediaType
from .image_to_str import image_to_str

from anthropic.types.text_block_param import TextBlockParam
from anthropic.types.image_block_param import ImageBlockParam
from anthropic.types.document_block_param import DocumentBlockParam
from anthropic.types.plain_text_source_param import PlainTextSourceParam
from anthropic.types.content_block_source_param import ContentBlockSourceParam
from anthropic.types.url_pdf_source_param import URLPDFSourceParam
from anthropic.types.base64_pdf_source_param import Base64PDFSourceParam

__all__ = ( "document_to_str", )

def _text_or_image_to_str(content: (str | TextBlockParam | ImageBlockParam)) -> str:
    if isinstance(content, str): return content
    content_type: ContentType = get_attr_or_item(content, "type")
    if content_type == CONTENT_TYPE_TEXT:
        return get_attr_or_item(content, "type")
    elif content_type == CONTENT_TYPE_IMAGE:
        return image_to_str(content)
    else:
        return f"<error>\n<message>Content type \"{content_type}\" not permitted inside document</message>\n<content>{content!r}</content>\n</error>"

def document_to_str(
        document: DocumentBlockParam,
        document_index: Optional[int] = None,
) -> str:
    document_source: Final[PlainTextSourceParam | ContentBlockSourceParam | URLPDFSourceParam | Base64PDFSourceParam] = get_attr_or_item(document, "source")
    document_source_type: Final[DocumentSourceType] = get_attr_or_item(document_source, "type")
    document_content_str: str = ""
    if document_source_type == DOCUMENT_SOURCE_TYPE_TEXT:
        document_content_str = get_attr_or_item(document_source, "data")
    elif document_source_type == DOCUMENT_SOURCE_TYPE_CONTENT:
        document_content_str = "".join(map(_text_or_image_to_str, get_attr_or_item(document_source, "content")))
    else:
        # TODO: handle PDF content
        document_content_str = f"<error>\n<message>Unhandled document source type: \"{document_source_type}\"</message>\n<content>{document_source!r}</content>\n</error>"

    document_context: Final[Optional[str]] = get_attr_or_item(document, "context")
    document_media_type: Final[Optional[str]] = get_attr_or_item(document_source, "media_type")
    document_title: Final[Optional[str]] = get_attr_or_item(document, "title")

    return "".join(filter(None, (
        (
            "<antml:document" +
            " ".join(filter(None, map(
                (lambda attr_and_value: (f"{attr_and_value[0]}=\"{attr_and_value[1]}\"" if attr_and_value[1] is not None else None)),
                (
                    ("index", document_index),
                    ("media_type", document_media_type),
                )
            ))) +
            ">"
        ),
        (f"<antml:source>{document_title}</antml:source>" if document_title else None),
        (f"<antml:document_context>{document_context}</antml:document_context>" if document_context else None),
        f"<antml:document_content>{document_content_str}</antml:document_content>",
        "</antml:document>"
    )))
