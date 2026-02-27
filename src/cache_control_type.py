"""Values for the `cache_control.type` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "CacheControlType",
    "CACHE_CONTROL_TYPE_EPHEMERAL",
)

CACHE_CONTROL_TYPE_EPHEMERAL: Final[Literal["ephemeral"]] = "ephemeral"

type CacheControlType = CACHE_CONTROL_TYPE_EPHEMERAL
