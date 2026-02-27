"""Values for the `cache_control` property in the Anthropic API."""

from typing import (
    Final,
)

from .cache_control_type import CACHE_CONTROL_TYPE_EPHEMERAL
from .cache_control_ephemeral_ttl import (
    CACHE_CONTROL_EPHEMERAL_TTL_5M,
    CACHE_CONTROL_EPHEMERAL_TTL_1H,
)

from anthropic.types.cache_control_ephemeral_param import CacheControlEphemeralParam

__all__ = (
    "CACHE_CONTROL_EPHEMERAL_PARAM_5M",
    "CACHE_CONTROL_EPHEMERAL_PARAM_1H",
)

CACHE_CONTROL_EPHEMERAL_PARAM_5M: Final[CacheControlEphemeralParam] = CacheControlEphemeralParam(
    type=CACHE_CONTROL_TYPE_EPHEMERAL,
    ttl=CACHE_CONTROL_EPHEMERAL_TTL_5M,
)

CACHE_CONTROL_EPHEMERAL_PARAM_1H: Final[CacheControlEphemeralParam] = CacheControlEphemeralParam(
    type=CACHE_CONTROL_TYPE_EPHEMERAL,
    ttl=CACHE_CONTROL_EPHEMERAL_TTL_1H,
)
