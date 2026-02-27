from typing import (
    Final,
    Literal,
)

__all__ = (
    "ImageMediaType",
    "IMAGE_MEDIA_TYPE_JPEG",
    "IMAGE_MEDIA_TYPE_PNG",
    "IMAGE_MEDIA_TYPE_GIF",
    "IMAGE_MEDIA_TYPE_WEBP",
)

IMAGE_MEDIA_TYPE_JPEG: Final[Literal["image/jpeg"]] = "image/jpeg"
IMAGE_MEDIA_TYPE_PNG: Final[Literal["image/png"]] = "image/png"
IMAGE_MEDIA_TYPE_GIF: Final[Literal["image/gif"]] = "image/gif"
IMAGE_MEDIA_TYPE_WEBP: Final[Literal["image/webp"]] = "image/webp"

type ImageMediaType = (
    IMAGE_MEDIA_TYPE_JPEG |
    IMAGE_MEDIA_TYPE_PNG |
    IMAGE_MEDIA_TYPE_GIF |
    IMAGE_MEDIA_TYPE_WEBP
)
