"""Values for the `cache_control.ttl` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "CacheControlEphemeralTTL",
    "CACHE_CONTROL_EPHEMERAL_TTL_5M",
    "CACHE_CONTROL_EPHEMERAL_TTL_1H",
)

CACHE_CONTROL_EPHEMERAL_TTL_5M: Final[Literal["5m"]] = "5m"
CACHE_CONTROL_EPHEMERAL_TTL_1H: Final[Literal["1h"]] = "1h"

type CacheControlEphemeralTTL = (
    CACHE_CONTROL_EPHEMERAL_TTL_5M |
    CACHE_CONTROL_EPHEMERAL_TTL_1H
)
