from typing import (
    Final,
)

from ._utils import (
    get_attr_or_item,
)
from .image_source_type import (
    ImageSourceType,
    IMAGE_SOURCE_TYPE_URL,
    IMAGE_SOURCE_TYPE_BASE64,
)
from .image_media_type import ImageMediaType

from anthropic.types.image_block_param import ImageBlockParam
from anthropic.types.url_image_source_param import URLImageSourceParam
from anthropic.types.base64_image_source_param import Base64ImageSourceParam

__all__ = ( "image_to_str", )

def image_to_str(image: ImageBlockParam) -> str:
    image_source: Final[URLImageSourceParam | Base64ImageSourceParam] = get_attr_or_item(image, "source")
    image_source_type: Final[ImageSourceType] = get_attr_or_item(image_source, "type")
    image_source_str: str = ""
    if image_source_type == IMAGE_SOURCE_TYPE_URL:
        image_source_str = get_attr_or_item(image_source, "url")
    elif image_source_type == IMAGE_SOURCE_TYPE_BASE64:
        image_media_type: Final[ImageMediaType] = get_attr_or_item(image_source, "media_type")
        image_data: str = get_attr_or_item(image_source, "data")
        image_source_str = f"data:{image_media_type};base64,{image_data}"
    else:
        return f"<error>\n<message>Unknown image source type: \"{image_source_type}\"</message>\n<content>{image_source!r}</content>\n</error>"
    # TODO: image index
    return f"<img src=\"{image_source_str}\"/>"
