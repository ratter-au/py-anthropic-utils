"""Values for the `message_batch.processing_status` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "MessageBatchProcessingStatus",
    "MESSAGE_BATCH_PROCESSING_STATUS_IN_PROGRESS",
    "MESSAGE_BATCH_PROCESSING_STATUS_CANCELING",
    "MESSAGE_BATCH_PROCESSING_STATUS_ENDED",
)

MESSAGE_BATCH_PROCESSING_STATUS_IN_PROGRESS: Final[Literal["in_progress"]] = "in_progress"
MESSAGE_BATCH_PROCESSING_STATUS_CANCELING: Final[Literal["canceling"]] = "canceling"
MESSAGE_BATCH_PROCESSING_STATUS_ENDED: Final[Literal["ended"]] = "ended"

type MessageBatchProcessingStatus = (
    MESSAGE_BATCH_PROCESSING_STATUS_IN_PROGRESS |
    MESSAGE_BATCH_PROCESSING_STATUS_CANCELING |
    MESSAGE_BATCH_PROCESSING_STATUS_ENDED
)
