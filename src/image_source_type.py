"""Values for the `image.source.type` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "ImageSourceType",
    "IMAGE_SOURCE_TYPE_URL",
    "IMAGE_SOURCE_TYPE_BASE64",
)

IMAGE_SOURCE_TYPE_URL: Final[Literal["url"]] = "url"
IMAGE_SOURCE_TYPE_BASE64: Final[Literal["base64"]] = "base64"

type ImageSourceType = (
    IMAGE_SOURCE_TYPE_URL |
    IMAGE_SOURCE_TYPE_BASE64
)
