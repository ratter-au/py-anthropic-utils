from typing import (
    Final,
)
from collections.abc import (
    Iterable,
    AsyncIterator,
)
from asyncio import (
    sleep as asyncio_sleep,
)

from anthropic import (
    AsyncAnthropic,
    APIError as AnthropicAPIError,
)
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages import (
    MessageBatch,
    MessageBatchResult,
    MessageBatchErroredResult,
    MessageBatchExpiredResult,
    MessageBatchSucceededResult,
    MessageBatchIndividualResponse,
)
from anthropic.types.messages.batch_create_params import (
    Request as MessageBatchCreateRequest,
)
from anthropic.types.shared import ErrorObject as AnthropicErrorObject
from anthropic.types.thinking_config_enabled_param import ThinkingConfigEnabledParam
from anthropic.types.thinking_config_disabled_param import ThinkingConfigDisabledParam

from .message_batch_processing_status import (
    MESSAGE_BATCH_PROCESSING_STATUS_ENDED,
)

__all__ = ( "message_batch_submit_and_poll_until_completion", )

from logging import getLogger

logger = getLogger("anthropic_utils.message_batch_submit_and_poll_until_completion")

async def message_batch_submit_and_poll_until_completion(
        client: AsyncAnthropic,
        poll_interval: int,
        requests: Iterable[MessageBatchCreateRequest],
) -> AsyncIterator[MessageBatchIndividualResponse]:
    """Submit a message batch, poll until it's completed, and iterate asynchronously over the results."""
    logger.debug("Submitting message batch...")
    batch: MessageBatch = await client.messages.batches.create(requests=requests)
    batch_id: Final[str] = batch.id
    logger.debug(f"Submitted message batch ({batch_id})")
    while batch.processing_status != MESSAGE_BATCH_PROCESSING_STATUS_ENDED:
        logger.debug(f"Sleeping for {poll_interval} seconds")
        await asyncio_sleep(poll_interval)
        logger.debug(f"Checking status of message batch ({batch_id})")
        batch = await client.messages.batches.retrieve(batch_id)
        logger.debug(batch.request_counts.model_dump_json())
    logger.debug(f"Message batch ({batch_id}) finished processing; fetching results...")
    async for response in await client.messages.batches.results(batch_id):
        logger.debug(f"Received result for request {response.custom_id!r}")
        yield response
    logger.debug(f"Finished receiving results for message batch ({batch_id})")
