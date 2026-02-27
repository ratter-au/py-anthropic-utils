"""Values for the `message.stop_reason` property in the Anthropic API."""

from typing import (
    Final,
    Literal,
)

__all__ = (
    "MessageStopReason",
    "MESSAGE_STOP_REASON_END_TURN",
    "MESSAGE_STOP_REASON_MAX_TOKENS",
    "MESSAGE_STOP_REASON_STOP_SEQUENCE",
    "MESSAGE_STOP_REASON_TOOL_USE",
    "MESSAGE_STOP_REASON_PAUSE_TURN",
    "MESSAGE_STOP_REASON_COMPACTION",
    "MESSAGE_STOP_REASON_REFUSAL",
    "MESSAGE_STOP_REASON_MODEL_CONTEXT_WINDOW_EXCEEDED",
)

MESSAGE_STOP_REASON_END_TURN: Final[Literal["end_turn"]] = "end_turn"
MESSAGE_STOP_REASON_MAX_TOKENS: Final[Literal["max_tokens"]] = "max_tokens"
MESSAGE_STOP_REASON_STOP_SEQUENCE: Final[Literal["stop_sequence"]] = "stop_sequence"
MESSAGE_STOP_REASON_TOOL_USE: Final[Literal["tool_use"]] = "tool_use"
MESSAGE_STOP_REASON_PAUSE_TURN: Final[Literal["pause_turn"]] = "pause_turn"
MESSAGE_STOP_REASON_COMPACTION: Final[Literal["compaction"]] = "compaction"
MESSAGE_STOP_REASON_REFUSAL: Final[Literal["refusal"]] = "refusal"
MESSAGE_STOP_REASON_MODEL_CONTEXT_WINDOW_EXCEEDED: Final[Literal["model_context_window_exceeded"]] = "model_context_window_exceeded"

type MessageStopReason = (
    MESSAGE_STOP_REASON_END_TURN |
    MESSAGE_STOP_REASON_MAX_TOKENS |
    MESSAGE_STOP_REASON_STOP_SEQUENCE |
    MESSAGE_STOP_REASON_TOOL_USE |
    MESSAGE_STOP_REASON_PAUSE_TURN |
    MESSAGE_STOP_REASON_COMPACTION |
    MESSAGE_STOP_REASON_REFUSAL |
    MESSAGE_STOP_REASON_MODEL_CONTEXT_WINDOW_EXCEEDED
)
