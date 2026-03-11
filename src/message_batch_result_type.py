"""Values for the `message_batch.result.type` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "MessageBatchResultType",
    "MESSAGE_BATCH_RESULT_TYPE_CANCELED",
    "MESSAGE_BATCH_RESULT_TYPE_ERRORED",
    "MESSAGE_BATCH_RESULT_TYPE_EXPIRED",
    "MESSAGE_BATCH_RESULT_TYPE_SUCCEEDED",
)


MESSAGE_BATCH_RESULT_TYPE_CANCELED: Final[Literal["canceled"]] = "canceled"
MESSAGE_BATCH_RESULT_TYPE_ERRORED: Final[Literal["errored"]] = "errored"
MESSAGE_BATCH_RESULT_TYPE_EXPIRED: Final[Literal["expired"]] = "expired"
MESSAGE_BATCH_RESULT_TYPE_SUCCEEDED: Final[Literal["succeeded"]] = "succeeded"

type MessageBatchResultType = (
    MESSAGE_BATCH_RESULT_TYPE_CANCELED |
    MESSAGE_BATCH_RESULT_TYPE_ERRORED |
    MESSAGE_BATCH_RESULT_TYPE_EXPIRED |
    MESSAGE_BATCH_RESULT_TYPE_SUCCEEDED
)
